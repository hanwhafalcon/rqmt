from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Enum
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from ..core.database import Base


class RequirementCategory(str, enum.Enum):
    MANDATORY = "mandatory"
    OPTIONAL = "optional"
    UNKNOWN = "unknown"


class LinkType(str, enum.Enum):
    DERIVES_FROM = "derives_from"
    SATISFIES = "satisfies"
    VERIFIES = "verifies"
    CONFLICTS_WITH = "conflicts_with"
    DEPENDS_ON = "depends_on"
    RELATED_TO = "related_to"


class Folder(Base):
    __tablename__ = "folders"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    parent_id = Column(Integer, ForeignKey("folders.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    parent = relationship("Folder", remote_side=[id], backref="children")
    requirements = relationship("Requirement", back_populates="folder", cascade="all, delete-orphan")


class Requirement(Base):
    __tablename__ = "requirements"

    id = Column(Integer, primary_key=True, index=True)
    identifier = Column(String(50), unique=True, index=True, nullable=False)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=False)
    category = Column(Enum(RequirementCategory), default=RequirementCategory.UNKNOWN)

    # NLP extracted fields
    actor = Column(String(255), nullable=True)
    verb = Column(String(255), nullable=True)
    entity = Column(String(255), nullable=True)

    # Metadata
    priority = Column(String(20), default="medium")
    status = Column(String(50), default="draft")
    folder_id = Column(Integer, ForeignKey("folders.id"), nullable=True)

    # Timestamps
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    folder = relationship("Folder", back_populates="requirements")
    source_links = relationship(
        "RequirementLink",
        foreign_keys="RequirementLink.source_id",
        back_populates="source",
        cascade="all, delete-orphan"
    )
    target_links = relationship(
        "RequirementLink",
        foreign_keys="RequirementLink.target_id",
        back_populates="target",
        cascade="all, delete-orphan"
    )


class RequirementLink(Base):
    __tablename__ = "requirement_links"

    id = Column(Integer, primary_key=True, index=True)
    source_id = Column(Integer, ForeignKey("requirements.id"), nullable=False)
    target_id = Column(Integer, ForeignKey("requirements.id"), nullable=False)
    link_type = Column(Enum(LinkType), nullable=False)
    description = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    source = relationship("Requirement", foreign_keys=[source_id], back_populates="source_links")
    target = relationship("Requirement", foreign_keys=[target_id], back_populates="target_links")
