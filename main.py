from datetime import date, time
import random
from chess import *
import time
import threading
from db import Connection, Base, engine



'''
def clear():
    print('\033[2J\033[H', end='')


def render(tournament_manager:TournamentManager, tournament_id:str):
    clear();
    print(tournament_manager.display_tournament(tournament_id))
    



def main():

    players = [
        Player("MagnusCarlsen", "magnus@example.com", date(1990, 11, 30), Gender.MALE, 2850),
        Player("HikaruNakamura", "hikaru@example.com", date(1987, 12, 9), Gender.MALE, 2750),
        Player("HouYifan", "hou.yifan@example.com", date(1994, 2, 27), Gender.FEMALE, 2650),
        Player("JuditPolgar", "judit@example.com", date(1976, 7, 23), Gender.FEMALE, 2735),
        Player("GukeshD", "gukesh@example.com", date(2006, 5, 29), Gender.MALE, 2750),
        Player("AnnaCramling", "anna@example.com", date(2002, 4, 30), Gender.FEMALE, 2100),
        Player("LevyRozman", "levy@example.com", date(1995, 12, 5), Gender.MALE, 2300),
        Player("GothamChess", "gotham@example.com", date(1995, 12, 5), Gender.OTHER, 2300),  # Same person, different gender
        Player("AliceWonder", "alice@example.com", date(1998, 3, 15), Gender.FEMALE),  # Default ELO 1200
        Player("BobBuilder", "bob@example.com", date(1992, 7, 22), Gender.MALE, 1500),
        Player("CarolDanvers", "carol@example.com", date(1985, 10, 17), Gender.FEMALE, 1800),
        Player("DavidSmith", "david@example.com", date(2000, 1, 5), Gender.MALE, 950),
        Player("EvaGreen", "eva@example.com", date(1995, 6, 10), Gender.FEMALE, 2600),
        Player("FrankLee", "frank@example.com", date(1988, 9, 25), Gender.MALE, 2200),
    ]
    
    tournament = Tournament(
            "Richmond Blitz Tournament",
            "London, UK",
            IntRange(2, 16),
            TournamentCategory.SENIOR,
            IntRange(0, 3000),
        )

    tournament_manager = TournamentManager(MatchManager())
    tournament_manager.encode_tournament(tournament)

    for p in players:
        tournament_manager.register_player(p,tournament.id)

    tournament_manager.start_tournament(tournament.id)

    while tournament_manager.next_round(tournament.id,simulate_score=True):
        render(tournament_manager,tournament.id)
        time.sleep(1)
        pass
'''

def register_users(manager:TournamentManager):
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

    for p in players:
        manager.register_player(p)

def register_tournament(manager:TournamentManager):
    tournaments = [
        Tournament(
            "Richmond Blitz Tournament",
            "London, UK",
            IntRange(2, 16),
            TournamentCategory.SENIOR,
            IntRange(0, 3000),
        )
    ] 

    for t in tournaments:
        manager.register_tournament(t)

def main():
    #Base.metadata.create_all(engine)
    manager = TournamentManager(MatchManager())
    #register_users(manager)
    #manager.show_playes()
    #manager.show_tournaments()

    #register_tournament(manager)
    manager.enroll_player(3,1)


    pass


if __name__ == '__main__':
    main()
