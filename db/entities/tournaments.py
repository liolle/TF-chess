from datetime import datetime
from sqlalchemy import CheckConstraint, String, Boolean, UniqueConstraint 
from sqlalchemy.dialects.postgresql import INT4RANGE
from sqlalchemy.orm import Mapped, mapped_column, relationship
from db import Base, Games

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from db import Tournaments, Users


class Tournaments(Base):
    __tablename__ = "tournaments"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50), nullable=False)
    elo_requirement: Mapped[INT4RANGE] = mapped_column(INT4RANGE,default="[0,3000]",nullable=False)
    woman_only: Mapped[bool] = mapped_column(Boolean,default=False, nullable=False)
    location: Mapped[str] = mapped_column(String(200), nullable=False)
    capacity: Mapped[INT4RANGE] = mapped_column(INT4RANGE, nullable=False)
    size:Mapped[int] = mapped_column(default=0, nullable=False)
    round:Mapped[int] = mapped_column(default=0,nullable=False)


    # relationships
    games: Mapped[list["Games"]] = relationship(
        "Games",
        foreign_keys="Games.tournament_id",
        back_populates="tournament"
    )

    players : Mapped[list["Users"]] = relationship(
        "PlayerTournaments",
        foreign_keys="PlayerTournaments.tournament_id",
        back_populates="tournament",
        cascade="all, delete-orphan"
    )

    __table_args__ = (
        CheckConstraint("round >=0", name="ck_tournaments_round"),
        CheckConstraint("size >=0", name="ck_tournaments_size"),
        UniqueConstraint("name", name="uk_tournaments_name"),

    )

