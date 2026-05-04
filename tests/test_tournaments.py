import pytest
from datetime import date
from chess import *
from chess.types import player

@pytest.mark.parametrize("name,location,capacity,elo_requirement",[
    ("","London",IntRange(2,32),IntRange(0,3000)),
    ("Southall Junior ECF Rapidplay","",IntRange(2,32),IntRange(0,3000)),
    ("Southall Junior ECF Rapidplay","London",IntRange(1,32),IntRange(0,3000)),
    ("Southall Junior ECF Rapidplay","London",IntRange(2,40),IntRange(0,3000)),
    ("Southall Junior ECF Rapidplay","London",IntRange(2,32),IntRange(-1,3000)),
    ("Southall Junior ECF Rapidplay","London",IntRange(2,32),IntRange(500,3200)),
])
def test_invalid_initialisation(name,location,capacity,elo_requirement):
    with pytest.raises(TournamentException):
        print(Tournament(name,location,capacity,TournamentCategory.JUNIOR,elo_requirement))


def test_tournament_registration_duplicate(chestPlayers:list["Player"]):
    t_manager = TournamentManager(MatchManager())
    tour = t_manager.create_tournament("Southall Junior ECF Rapidplay","London",IntRange(2,32),IntRange(0,3000),TournamentCategory.SENIOR)

    assert tour != None

    first_registation = t_manager.register_player(chestPlayers[0],tour.id)
    second_registation = t_manager.register_player(chestPlayers[0],tour.id)
    assert first_registation == True
    assert second_registation == False

    assert tour.size == 1

def test_tournament_registration_no_space(chestPlayers:list["Player"]):
    t_manager = TournamentManager(MatchManager())
    tour = t_manager.create_tournament("Southall Junior ECF Rapidplay","London",IntRange(2,4),IntRange(0,3000),TournamentCategory.SENIOR)

    assert tour != None

    for i in range(0,4):
        registered = t_manager.register_player(chestPlayers[i],tour.id)
        assert registered == True

    last_registation = t_manager.register_player(chestPlayers[4],tour.id)

    assert last_registation == False

    assert tour.size == 4

def test_tournament_registration_invalid_rank():
    t_manager = TournamentManager(MatchManager())
    tour = t_manager.create_tournament("Southall Junior ECF Rapidplay","London",IntRange(2,12),IntRange(0,1500),TournamentCategory.SENIOR)
    assert tour != None

    players = [
        Player("AliceWonder", "alice@example.com", date(1998, 3, 15), Gender.FEMALE),  # Default ELO 1200
        Player("BobBuilder", "bob@example.com", date(1992, 7, 22), Gender.MALE, 1500),
        Player("CarolDanvers", "carol@example.com", date(1985, 10, 17), Gender.FEMALE, 1800),
        Player("DavidSmith", "david@example.com", date(2000, 1, 5), Gender.MALE, 950),
        Player("EvaGreen", "eva@example.com", date(1995, 6, 10), Gender.FEMALE, 2600),
    ]

    registered = t_manager.register_player(players[0],tour.id)
    assert registered == True
    registered = t_manager.register_player(players[1],tour.id)
    assert registered == True
    registered = t_manager.register_player(players[2],tour.id)
    assert registered == False
    registered = t_manager.register_player(players[3],tour.id)
    assert registered == True
    registered = t_manager.register_player(players[4],tour.id)
    assert registered == False

def test_tournament_registration_invalid_category_junior():
    # age<18
    t_manager = TournamentManager(MatchManager())
    tour = t_manager.create_tournament("Southall Junior ECF Rapidplay","London",IntRange(2,12),IntRange(0,3000),TournamentCategory.JUNIOR)
    assert tour != None

    players = [
        Player("AliceWonder", "alice@example.com", date(1998, 3, 15), Gender.FEMALE), 
        Player("BobBuilder", "bob@example.com", date(2010, 7, 22), Gender.MALE, 1500),
        Player("CarolDanvers", "carol@example.com", date(1985, 10, 17), Gender.FEMALE, 1800),
        Player("DavidSmith", "david@example.com", date(2016, 1, 5), Gender.MALE, 950),
    ]

    registered = t_manager.register_player(players[0],tour.id)
    assert registered == False
    registered = t_manager.register_player(players[1],tour.id)
    assert registered == True
    registered = t_manager.register_player(players[2],tour.id)
    assert registered == False
    registered = t_manager.register_player(players[3],tour.id)
    assert registered == True


def test_tournament_registration_invalid_gender():
    # age<18
    t_manager = TournamentManager(MatchManager())
    tour = t_manager.create_tournament("Southall Junior ECF Rapidplay","London",IntRange(2,12),IntRange(0,3000),TournamentCategory.SENIOR,woman_only=True)
    assert tour != None

    players = [
        Player("AliceWonder", "alice@example.com", date(1998, 3, 15), Gender.FEMALE), 
        Player("BobBuilder", "bob@example.com", date(2010, 7, 22), Gender.MALE, 1500),
        Player("CarolDanvers", "carol@example.com", date(1985, 10, 17), Gender.FEMALE, 1800),
        Player("DavidSmith", "david@example.com", date(2016, 1, 5), Gender.MALE, 950),
    ]

    registered = t_manager.register_player(players[0],tour.id)
    assert registered == True
    registered = t_manager.register_player(players[1],tour.id)
    assert registered == False
    registered = t_manager.register_player(players[2],tour.id)
    assert registered == True
    registered = t_manager.register_player(players[3],tour.id)
    assert registered == False

def test_tournament_withdraw():
    t_manager = TournamentManager(MatchManager())
    tour = t_manager.create_tournament("Southall Junior ECF Rapidplay","London",IntRange(2,12),IntRange(0,3000),TournamentCategory.SENIOR)
    assert tour != None

    players = [
        Player("AliceWonder", "alice@example.com", date(1998, 3, 15), Gender.FEMALE),  # Default ELO 1200
        Player("BobBuilder", "bob@example.com", date(1992, 7, 22), Gender.MALE, 1500),
        Player("CarolDanvers", "carol@example.com", date(1985, 10, 17), Gender.FEMALE, 1800),
        Player("DavidSmith", "david@example.com", date(2000, 1, 5), Gender.MALE, 950),
        Player("EvaGreen", "eva@example.com", date(1995, 6, 10), Gender.FEMALE, 2600),
    ]

    registered = t_manager.register_player(players[0],tour.id)
    registered = t_manager.register_player(players[1],tour.id)
    registered = t_manager.register_player(players[2],tour.id)
    registered = t_manager.register_player(players[3],tour.id)
    registered = t_manager.register_player(players[4],tour.id)


    registered = t_manager.register_player(players[0],tour.id)
    assert registered == False

    withdraw = t_manager.withdraw_player(players[0],tour.id)
    assert withdraw == True
    assert tour.size == 4

    withdraw = t_manager.withdraw_player(players[0],tour.id)
    assert withdraw == False

def test_tournament_withdraw_started():
    t_manager = TournamentManager(MatchManager())
    tour = t_manager.create_tournament("Southall Junior ECF Rapidplay","London",IntRange(2,12),IntRange(0,3000),TournamentCategory.SENIOR)
    assert tour != None

    players = [
        Player("AliceWonder", "alice@example.com", date(1998, 3, 15), Gender.FEMALE),  # Default ELO 1200
        Player("BobBuilder", "bob@example.com", date(1992, 7, 22), Gender.MALE, 1500),
        Player("CarolDanvers", "carol@example.com", date(1985, 10, 17), Gender.FEMALE, 1800),
        Player("DavidSmith", "david@example.com", date(2000, 1, 5), Gender.MALE, 950),
        Player("EvaGreen", "eva@example.com", date(1995, 6, 10), Gender.FEMALE, 2600),
    ]

    t_manager.register_player(players[0],tour.id)
    t_manager.register_player(players[1],tour.id)
    t_manager.register_player(players[2],tour.id)
    t_manager.register_player(players[3],tour.id)
    t_manager.register_player(players[4],tour.id)

    t_manager.start_tournament(tour.id)

    withdraw = t_manager.withdraw_player(players[0],tour.id)
    assert withdraw == False
    assert tour.size == 5

def test_tournament_registration_started():
    t_manager = TournamentManager(MatchManager())
    tour = t_manager.create_tournament("Southall Junior ECF Rapidplay","London",IntRange(2,12),IntRange(0,3000),TournamentCategory.SENIOR)
    assert tour != None

    players = [
        Player("AliceWonder", "alice@example.com", date(1998, 3, 15), Gender.FEMALE),  # Default ELO 1200
        Player("BobBuilder", "bob@example.com", date(1992, 7, 22), Gender.MALE, 1500),
        Player("CarolDanvers", "carol@example.com", date(1985, 10, 17), Gender.FEMALE, 1800),
        Player("DavidSmith", "david@example.com", date(2000, 1, 5), Gender.MALE, 950),
        Player("EvaGreen", "eva@example.com", date(1995, 6, 10), Gender.FEMALE, 2600),
    ]

    t_manager.register_player(players[0],tour.id)
    t_manager.register_player(players[1],tour.id)
    t_manager.register_player(players[2],tour.id)
    t_manager.register_player(players[3],tour.id)

    t_manager.start_tournament(tour.id)

    registered = t_manager.register_player(players[4],tour.id)

    assert registered == False
    assert tour.size == 4



def test_tournament_start():
    t_manager = TournamentManager(MatchManager())
    tour = t_manager.create_tournament("Southall Junior ECF Rapidplay","London",IntRange(2,12),IntRange(0,3000),TournamentCategory.SENIOR)
    assert tour != None

    players = [
        Player("AliceWonder", "alice@example.com", date(1998, 3, 15), Gender.FEMALE),  # Default ELO 1200
        Player("BobBuilder", "bob@example.com", date(1992, 7, 22), Gender.MALE, 1500),
    ]

    registered = t_manager.register_player(players[0],tour.id)
    registered = t_manager.register_player(players[1],tour.id)

    started = t_manager.start_tournament(tour.id)
    assert started == True
    started = t_manager.start_tournament(tour.id)
    assert started == False

    assert tour.status == TournamentStatus.IN_PROGESS



