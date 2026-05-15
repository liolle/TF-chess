from datetime import datetime
from sqlalchemy import CheckConstraint, String, Boolean, UniqueConstraint, PrimaryKeyConstraint, ForeignKey
from sqlalchemy.dialects.postgresql import INT4RANGE
from sqlalchemy.orm import Composite, Mapped, mapped_column, relationship
from db import Base, Games, Users

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from db import Tournaments

class PlayerTournaments(Base) :
    __tablename__ = "player_tournaments"
 
    player_id:Mapped[int] = mapped_column(ForeignKey("users.id"),nullable=False)
    tournament_id: Mapped[int] = mapped_column(ForeignKey("tournaments.id"),nullable=False)

    # Relationships
    player: Mapped["Users"] = relationship("Users",
                                           foreign_keys=[player_id],
                                           back_populates="tournaments")
    tournament: Mapped["Tournaments"] = relationship("Tournaments", 
                                                     foreign_keys=[tournament_id],
                                                     back_populates="players")

    __table_args__ = (
        PrimaryKeyConstraint('player_id', 'tournament_id', name='pk_player_tournament'),
    )
