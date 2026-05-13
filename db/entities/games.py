from sqlalchemy import String 
from sqlalchemy import CheckConstraint, String, Enum, ForeignKey 
from sqlalchemy.orm import Mapped, mapped_column, relationship

from db import Base
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from db import Users, Tournaments


class Games(Base):
    __tablename__ = "matches"

    id: Mapped[int] = mapped_column(primary_key=True)
    tournament_id: Mapped[int] = mapped_column(ForeignKey("tournaments.id"),nullable=False)
    black_player_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    white_player_id: Mapped[int] = mapped_column(ForeignKey("users.id"),nullable=False)
    round: Mapped[int] = mapped_column(nullable=False)
    result: Mapped[str] = mapped_column(String(20),nullable=True)

    # Relationships
    # Only for ORM puposes, does not show up in the table 
    # We still need to specify ForeignKey when we map 
    # the class attribute to a db table field 

    black_player: Mapped["Users"] = relationship(
        "Users",
        foreign_keys=[black_player_id],
        back_populates="games_as_black",
        uselist=False
    )
    
    white_player: Mapped["Users"] = relationship(
        "Users",
        foreign_keys=[white_player_id],
        back_populates="games_as_white",
        uselist=False
    )
    
    tournament: Mapped["Tournaments"] = relationship(
        "Tournaments",
        foreign_keys=[tournament_id],
        back_populates="games",
        uselist=False
    )
    

    __table_args__ = (
        CheckConstraint("result IN ('white', 'black', 'draw')", name="ck_mathes_result"),
        CheckConstraint("round >= 0", name="ck_mathes_round"),
        CheckConstraint("black_player_id != white_player_id", name="ck_mathes_players")
    )


