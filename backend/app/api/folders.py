from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from ..core.database import get_db
from ..models.requirement import Folder
from ..schemas.requirement import FolderCreate, FolderUpdate, FolderResponse

router = APIRouter()


@router.post("/", response_model=FolderResponse)
def create_folder(folder: FolderCreate, db: Session = Depends(get_db)):
    """Create a new folder."""
    db_folder = Folder(**folder.model_dump())
    db.add(db_folder)
    db.commit()
    db.refresh(db_folder)
    return db_folder


@router.get("/", response_model=List[FolderResponse])
def get_folders(
    skip: int = 0,
    limit: int = 100,
    parent_id: int = None,
    db: Session = Depends(get_db)
):
    """Get all folders with optional parent filtering."""
    query = db.query(Folder)

    if parent_id is not None:
        query = query.filter(Folder.parent_id == parent_id)

    folders = query.offset(skip).limit(limit).all()
    return folders


@router.get("/{folder_id}", response_model=FolderResponse)
def get_folder(folder_id: int, db: Session = Depends(get_db)):
    """Get a specific folder by ID."""
    folder = db.query(Folder).filter(Folder.id == folder_id).first()
    if not folder:
        raise HTTPException(status_code=404, detail="Folder not found")
    return folder


@router.put("/{folder_id}", response_model=FolderResponse)
def update_folder(
    folder_id: int,
    folder: FolderUpdate,
    db: Session = Depends(get_db)
):
    """Update a folder."""
    db_folder = db.query(Folder).filter(Folder.id == folder_id).first()
    if not db_folder:
        raise HTTPException(status_code=404, detail="Folder not found")

    update_data = folder.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_folder, field, value)

    db.commit()
    db.refresh(db_folder)
    return db_folder


@router.delete("/{folder_id}")
def delete_folder(folder_id: int, db: Session = Depends(get_db)):
    """Delete a folder."""
    folder = db.query(Folder).filter(Folder.id == folder_id).first()
    if not folder:
        raise HTTPException(status_code=404, detail="Folder not found")

    db.delete(folder)
    db.commit()
    return {"message": "Folder deleted successfully"}
