from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from ..core.database import get_db
from ..models.requirement import Requirement
from ..schemas.requirement import (
    RequirementCreate,
    RequirementUpdate,
    RequirementResponse,
    RequirementAnalysis
)
from ..services.nlp_service import nlp_service

router = APIRouter()


@router.post("/", response_model=RequirementResponse)
def create_requirement(
    requirement: RequirementCreate,
    db: Session = Depends(get_db)
):
    """Create a new requirement with automatic NLP analysis."""
    # Analyze the requirement description using NLP
    analysis = nlp_service.analyze_requirement(requirement.description)

    # Generate identifier
    count = db.query(Requirement).count()
    identifier = f"REQ-{count + 1:04d}"

    # Create the requirement with NLP analysis
    db_requirement = Requirement(
        identifier=identifier,
        title=requirement.title,
        description=requirement.description,
        category=analysis['category'],
        actor=analysis['actor'],
        verb=analysis['verb'],
        entity=analysis['entity'],
        priority=requirement.priority,
        status=requirement.status,
        folder_id=requirement.folder_id
    )

    db.add(db_requirement)
    db.commit()
    db.refresh(db_requirement)
    return db_requirement


@router.get("/", response_model=List[RequirementResponse])
def get_requirements(
    skip: int = 0,
    limit: int = 100,
    folder_id: int = None,
    db: Session = Depends(get_db)
):
    """Get all requirements with optional filtering."""
    query = db.query(Requirement)

    if folder_id is not None:
        query = query.filter(Requirement.folder_id == folder_id)

    requirements = query.offset(skip).limit(limit).all()
    return requirements


@router.get("/{requirement_id}", response_model=RequirementResponse)
def get_requirement(requirement_id: int, db: Session = Depends(get_db)):
    """Get a specific requirement by ID."""
    requirement = db.query(Requirement).filter(Requirement.id == requirement_id).first()
    if not requirement:
        raise HTTPException(status_code=404, detail="Requirement not found")
    return requirement


@router.put("/{requirement_id}", response_model=RequirementResponse)
def update_requirement(
    requirement_id: int,
    requirement: RequirementUpdate,
    db: Session = Depends(get_db)
):
    """Update a requirement and re-analyze if description changed."""
    db_requirement = db.query(Requirement).filter(Requirement.id == requirement_id).first()
    if not db_requirement:
        raise HTTPException(status_code=404, detail="Requirement not found")

    # Update fields
    update_data = requirement.model_dump(exclude_unset=True)

    # If description is updated, re-analyze with NLP
    if 'description' in update_data:
        analysis = nlp_service.analyze_requirement(update_data['description'])
        update_data['category'] = analysis['category']
        update_data['actor'] = analysis['actor']
        update_data['verb'] = analysis['verb']
        update_data['entity'] = analysis['entity']

    for field, value in update_data.items():
        setattr(db_requirement, field, value)

    db.commit()
    db.refresh(db_requirement)
    return db_requirement


@router.delete("/{requirement_id}")
def delete_requirement(requirement_id: int, db: Session = Depends(get_db)):
    """Delete a requirement."""
    requirement = db.query(Requirement).filter(Requirement.id == requirement_id).first()
    if not requirement:
        raise HTTPException(status_code=404, detail="Requirement not found")

    db.delete(requirement)
    db.commit()
    return {"message": "Requirement deleted successfully"}


@router.post("/analyze", response_model=RequirementAnalysis)
def analyze_text(text: str):
    """Analyze requirement text without saving it."""
    analysis = nlp_service.analyze_requirement(text)
    return RequirementAnalysis(**analysis)
