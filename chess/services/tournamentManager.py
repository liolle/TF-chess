from inspect import signature
import random
from typing import Self

from sqlalchemy import select, case, and_
from sqlalchemy.dialects.postgresql import INT4RANGE
from chess import * 
from chess.dto import player, tournament
from db import Connection, Users, Tournaments, PlayerTournaments 

class TournamentManager:
    _tournaments: dict[int,"Tournament"]
    _tournaments_players: dict[int,list[str]]
    _registered_players: dict[int,Player]
    _match_manager: MatchManager
    _tournaments_stats: dict[int,dict[str,list]]

    @property
    def tournament(self)->list["Tournament"]:
        return list(self._tournaments.values()) 

    def __init__(self,matchManager:MatchManager) -> None:
        self._tournaments = {}
        self._tournaments_players = {}
        self._registered_players = {}
        self._match_manager = matchManager
        self._tournaments_stats = {}

    
    
    def encode_tournament(self, tournament:Tournament):
        if tournament.id in self._tournaments:
            return

        self._tournaments[tournament.id] = tournament
        self._tournaments_players[tournament.id] = [] 
        self._tournaments_stats[tournament.id] = {}

    def create_tournament(self, name:str, location:str, capacity:IntRange, elo_requirement:IntRange,category:TournamentCategory,woman_only=False)->Tournament|None:
        tour = Tournament(name,location,capacity,category,elo_requirement,woman_only) 
        self._tournaments[tour.id] = tour
        self._tournaments_players[tour.id] = []
        self._tournaments_stats[tour.id] = {}
        
        return tour
    
    def register_player(self,player:Player)->Player|None:

        try:
            with Connection() as con:
                user = Users(username=player.username, elo=player.elo,birth_date=player.birth_date,gender=player.gender.name)
                con.add(user)
                con.commit()
                con.refresh(user)
                player.id = user.id
            return player
        except Exception :
            print(f"Could not register {player.username} : (probably already exist in the database)")
            return None

    def register_tournament(self,tournament:Tournament)->Tournament|None:
        
        try:
            with Connection() as con:
                tour = Tournaments(name=tournament.name,
                                   elo_requirement=f"[{tournament.elo_requirement.min},{tournament.elo_requirement.max-1}]",
                                   woman_only=tournament.woman_only,
                                   location=tournament.location,
                                   capacity = f"[{tournament.capacity.min},{tournament.capacity.max-1}]")
                con.add(tour)
                con.commit()
                con.refresh(tour)
                #player.id = user.id
            return tournament
        except Exception as e:
            print(e)
            print(f"Could not register {tournament.name} : (probably already exist in the database)")
            return None

    def enroll_player(self,player_id:int, tournament_id:int):
        stm = select(
            Tournaments,
            case(
                (PlayerTournaments.player_id.is_(None), False),
                else_=True
            ).label("enrolled"),
            Users
        ).outerjoin(
            PlayerTournaments,
            and_(
                PlayerTournaments.tournament_id == Tournaments.id,
                PlayerTournaments.player_id == player_id
            )
        ).outerjoin(
            Users,
            and_(
                Users.id == player_id
            )
        ).where(Tournaments.id == tournament_id)

        tour = None 
        with Connection() as con:
            tour = con.execute(stm).first()
            
        
        if tour == None:
            return 
        
        # validate space left
        capacity = tour[0].capacity
        size = tour[0].size

        if size +1 > capacity.upper:
            print("No spot left")
            return 

        # validate rank
        elo_requirement = tour[0].elo_requirement
        elo = tour[2].elo
        if not (elo_requirement.lower <= elo <= elo_requirement.upper):
            print(f"Player does not meet the elo requirement: {elo} => {elo_requirement}")
            return 
        # validate gender
        woman_only = tour[0].woman_only
        gender = tour[2].gender
        if woman_only and gender == Gender.man: 
            print(f"Player does not meet gender requirement: woman_only = {woman_only}")
            return 
        # validate duplicate registration
        enrolled = tour[1]
        if enrolled :
            print(f"Player is already registered")
            return 

        player_tour = PlayerTournaments(player_id=player_id,tournament_id=tournament_id)
        tournament:Tournaments = tour[0]
        tournament.size += 1

        try:
            with Connection() as con:
                con.add(player_tour)
                con.commit()
                con.refresh(tournament)

        except Exception as e:
            pass
        print(f"{tournament.capacity}: {tournament.size}")

    def remove_player(self,player_id:int, tournament_id:int):
        pass

    def show_playes(self):
        stm = select(Users)
        users = []
        with Connection() as con:
            res = con.execute(stm).all()
            
            for usr in res:
                username = usr[0].username
                email = usr[0].email
                birth_date = usr[0].birth_date
                gender = usr[0].gender
                elo = usr[0].elo
                id = usr[0].id
                player = Player(username,email,birth_date,gender,elo)
                player.id = id
                print(player)
                users.append(player)
        return users


    def show_tournaments(self):
        stm = select(Tournaments)
        tournaments = []
        with Connection() as con:
            res = con.execute(stm).all()
            for tour in res:
                name = tour[0].name
                location = tour[0].location
                capacity:INT4RANGE = tour[0].capacity
                elo_requirement:INT4RANGE = tour[0].elo_requirement
                woman_only = tour[0].woman_only
                tnm = Tournament(name,location,IntRange(getattr(capacity,"lower"),getattr(capacity,"upper")),TournamentCategory.SENIOR,IntRange(getattr(elo_requirement,"lower"),getattr(elo_requirement,"upper")),woman_only) 
                print(tnm)
                tournaments.append(tnm)
                print(tour[0].games)
        return tournaments

    def show_tournament_playes(self, tournament_id:int):
        pass

    def withdraw_player(self,player:Player, tournament_id:str)->bool:
        if tournament_id not in self._tournaments:
            return False

        tour = self._tournaments[tournament_id]
        tour_players = self._tournaments_players[tour.id]

        if not tour.status == TournamentStatus.WAITING or not player.id in tour_players:
            return False

        idx = tour_players.index(player.id)
        if idx <0 :
            return False

        tour_players.remove(player.id)
        tour.size-=1

        return True


    def start_tournament(self,id:str)->bool:
        if id not in self._tournaments:
            return False

        tour = self._tournaments[id]
        self._match_manager.generate_matchs(tour.id,self._tournaments_players[tour.id])
        tour.round +=1

        return tour.start()


    def search(self, opitons, include_closed=False):
        result:list["Tournament"] = []

        for _,val in self._tournaments.items():

            if not include_closed and not val.is_open:
                continue

            if val.is_fiting_filter(opitons):
                result.append(val)

        return result

    def next_round(self, tournament_id:str ,simulate_score=False):
        if not tournament_id in self._tournaments:
            return False

        tour = self._tournaments[tournament_id]
        matchs:list["Match"] = self._match_manager.get_round_matchs(tournament_id,tour.round);
        if len(matchs) == 0 :
            return False

        if not tour.id in self._tournaments_stats: 
            self._tournaments_stats[tournament_id] = {}


        for match in matchs:
            if match.result == MatchResult.PLAYING and not simulate_score:
                return
            elif match.result == MatchResult.PLAYING:
                rnd = random.randint(0,100)
                if rnd <30:
                    self._match_manager.set_match_result(tournament_id,match.id,MatchResult.WHITE)
                elif rnd < 60:
                    self._match_manager.set_match_result(tournament_id,match.id,MatchResult.BLACK)
                else:
                    self._match_manager.set_match_result(tournament_id,match.id,MatchResult.DRAW)



            if not match.white_player_id in self._tournaments_stats[tournament_id]:
                self._tournaments_stats[tournament_id][match.white_player_id] = [0,0,0]


            if not match.black_player_id in self._tournaments_stats[tournament_id]:
                self._tournaments_stats[tournament_id][match.black_player_id] = [0,0,0]

            match match.result:
                case MatchResult.WHITE:
                    self._tournaments_stats[tournament_id][match.white_player_id][0]+=1
                    self._tournaments_stats[tournament_id][match.black_player_id][1]+=1
                    pass

                case MatchResult.BLACK:
                    self._tournaments_stats[tournament_id][match.white_player_id][1]+=1
                    self._tournaments_stats[tournament_id][match.black_player_id][0]+=1
                    pass

                case MatchResult.DRAW:
                    self._tournaments_stats[tournament_id][match.white_player_id][2]+=1
                    self._tournaments_stats[tournament_id][match.black_player_id][2]+=1
                    pass

        tour.round +=1
        return True


    def display_tournament(self,tournament_id:str)->str:
        if not tournament_id in self._tournaments:
            return ""

        tour = self._tournaments[tournament_id]
        tour_players = self._tournaments_players[tournament_id]
        result = [tour.__str__()]

        rank = []

        print(self._tournaments_stats)

        for p in tour_players:
            (w,l,d) = self._tournaments_stats[tournament_id][p]
            rank.append((f" - {self._registered_players[p]} \t| W:{w} L:{l} D:{d} | {w+0.5*d}",w+0.5*d))

        rank.sort(key=lambda x:x[1],reverse=True)

        for elem in rank:
            result.append(elem[0])

        result.append(self._match_manager.displayMatch(tournament_id,tour.round-1,self._registered_players))

        return "\n".join(result)
