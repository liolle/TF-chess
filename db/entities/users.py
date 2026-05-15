from datetime import datetime
from sqlalchemy import CheckConstraint, String, Enum, UniqueConstraint 
from sqlalchemy.orm import Mapped, mapped_column, relationship
from db import Base
from enum import Enum as pyEnum

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from db import Games, Tournaments


class GenderEnum(pyEnum):
    MAN = "man"
    WOMAN = "woman"
    OTHER = "other"

class Users(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(50), nullable=False)
    email: Mapped[str] = mapped_column(String(100), nullable=True)
    elo: Mapped[int] = mapped_column(nullable=False)
    birth_date:Mapped[datetime] = mapped_column(nullable=False) 
    gender: Mapped[str] = mapped_column(String(20), nullable=False)


    # Relationships
    # Only for ORM puposes, does not show up in the table 
    games_as_black: Mapped[list["Games"]] = relationship(
        "Games",
        foreign_keys="Games.black_player_id",
        back_populates="black_player"
    )
    
    games_as_white: Mapped[list["Games"]] = relationship(
        "Games",
        foreign_keys="Games.white_player_id",
        back_populates="white_player"
    )

    tournaments : Mapped[list["Tournaments"]] = relationship(
        "PlayerTournaments",
        foreign_keys="PlayerTournaments.player_id",
        back_populates="player",
        cascade="all, delete-orphan"
    )

    __table_args__ = (
        CheckConstraint("gender IN ('man', 'woman', 'other')", name="ck_users_gender"),
        UniqueConstraint("username", name="uk_users_username"),
        UniqueConstraint("email", name="uk_users_email"),
    )

