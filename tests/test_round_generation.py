import pytest
from datetime import date
from chess import *
from chess.types import player

def test_round_generation1(chestPlayers:list["Player"]):
    t_manager = TournamentManager()
    tour = t_manager.create_tournament("Southall Junior ECF Rapidplay","London",IntRange(2,32),IntRange(0,3000),TournamentCategory.SENIOR)
    assert tour != None

    for p in chestPlayers:
        t_manager.register_player(p,tour.id)

    t_manager.display_tournament(tour.id)

