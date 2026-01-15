from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from ..core.database import get_db
from ..models.requirement import RequirementLink
from ..schemas.requirement import RequirementLinkCreate, RequirementLinkResponse

router = APIRouter()


@router.post("/", response_model=RequirementLinkResponse)
def create_link(link: RequirementLinkCreate, db: Session = Depends(get_db)):
    """Create a new requirement link."""
    db_link = RequirementLink(**link.model_dump())
    db.add(db_link)
    db.commit()
    db.refresh(db_link)
    return db_link


@router.get("/", response_model=List[RequirementLinkResponse])
def get_links(
    skip: int = 0,
    limit: int = 100,
    requirement_id: int = None,
    db: Session = Depends(get_db)
):
    """Get all links with optional filtering by requirement."""
    query = db.query(RequirementLink)

    if requirement_id is not None:
        query = query.filter(
            (RequirementLink.source_id == requirement_id) |
            (RequirementLink.target_id == requirement_id)
        )

    links = query.offset(skip).limit(limit).all()
    return links


@router.get("/{link_id}", response_model=RequirementLinkResponse)
def get_link(link_id: int, db: Session = Depends(get_db)):
    """Get a specific link by ID."""
    link = db.query(RequirementLink).filter(RequirementLink.id == link_id).first()
    if not link:
        raise HTTPException(status_code=404, detail="Link not found")
    return link


@router.delete("/{link_id}")
def delete_link(link_id: int, db: Session = Depends(get_db)):
    """Delete a requirement link."""
    link = db.query(RequirementLink).filter(RequirementLink.id == link_id).first()
    if not link:
        raise HTTPException(status_code=404, detail="Link not found")

    db.delete(link)
    db.commit()
    return {"message": "Link deleted successfully"}
