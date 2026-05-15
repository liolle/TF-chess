import pytest
from datetime import date
from chess import Player,Gender, TournamentManager
from chess.services.matchManager import MatchManager

@pytest.fixture
def chestPlayers():
    players = [
        Player("MagnusCarlsen", "magnus@example.com", date(1990, 11, 30), Gender.man, 2850),
        Player("HikaruNakamura", "hikaru@example.com", date(1987, 12, 9), Gender.man, 2750),
        Player("HouYifan", "hou.yifan@example.com", date(1994, 2, 27), Gender.woman, 2650),
        Player("JuditPolgar", "judit@example.com", date(1976, 7, 23), Gender.woman, 2735),
        Player("GukeshD", "gukesh@example.com", date(2006, 5, 29), Gender.man, 2750),
        Player("AnnaCramling", "anna@example.com", date(2002, 4, 30), Gender.woman, 2100),
        Player("LevyRozman", "levy@example.com", date(1995, 12, 5), Gender.man, 2300),
        Player("GothamChess", "gotham@example.com", date(1995, 12, 5), Gender.other, 2300),  # Same person, different gender
        Player("AliceWonder", "alice@example.com", date(1998, 3, 15), Gender.woman),  # Default ELO 1200
        Player("BobBuilder", "bob@example.com", date(1992, 7, 22), Gender.man, 1500),
        Player("CarolDanvers", "carol@example.com", date(1985, 10, 17), Gender.woman, 1800),
        Player("DavidSmith", "david@example.com", date(2000, 1, 5), Gender.man, 950),
        Player("EvaGreen", "eva@example.com", date(1995, 6, 10), Gender.woman, 2600),
        Player("FrankLee", "frank@example.com", date(1988, 9, 25), Gender.man, 2200),
    ]
    return players


@pytest.fixture
def tounamentManagerState00():
    manager = TournamentManager(MatchManager())

