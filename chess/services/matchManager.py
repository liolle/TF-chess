import random
from chess import Match,Player,MatchResult
from db import Games, Connection
from sqlalchemy import select

class MatchManager:
    _matchs:dict[str,dict[str,"Match"]]


    def __init__(self) -> None:
        self._matchs = {}

    def set_match_result(self, tournament_id, match_id, result:MatchResult):
        if not tournament_id in self._matchs or not match_id in self._matchs[tournament_id]:
            return

        match = self._matchs[tournament_id][match_id]
        match.result = result

    def get_round_matchs(self,tournament_id,round):
        result = []

        if not tournament_id in self._matchs:
            return result

        for _,match in self._matchs[tournament_id].items():
            if match.round == round:
                result.append(match)

        return result
           
    def generate_matchs(self,tournament_id, players:list[str]):
        if tournament_id in self._matchs:
            return

        result:list["Match"] = []
        n = len(players)

        has_dummy = n % 2 == 1
        if has_dummy:
            players_with_dummy = players + ["BYE"]
            m = n + 1
        else:
            players_with_dummy = players
            m = n

        single_rr_rounds = []
        circle = list(range(1, m))
    
        for _ in range(m - 1):
            matches = []
            matches.append((0, circle[0]))
            
            for i in range(1, m//2):
                matches.append((circle[i], circle[-i]))
            
            single_rr_rounds.append(matches)
            circle = [circle[-1]] + circle[:-1]

        round_num = 1
        for round_matches in single_rr_rounds:
            for white_idx, black_idx in round_matches:
                white = players_with_dummy[white_idx]
                black = players_with_dummy[black_idx]
                if white != "BYE" and black != "BYE":
                    result.append(Match(tournament_id, white, black, round_num, ))
            round_num += 1

        for round_matches in single_rr_rounds:
            for white_idx, black_idx in round_matches:
                white = players_with_dummy[white_idx]
                black = players_with_dummy[black_idx]
                if white != "BYE" and black != "BYE":
                    result.append(Match(tournament_id, black, white, round_num))
            round_num += 1


        mtc = {}
        for match in result:
            mtc[match.id] = match

        self._matchs[tournament_id] = mtc



    def displayMatch(self, tournament_id:str,round:int, players_info: dict[str,"Player"]):
        if not tournament_id in self._matchs:
            return ""

        result = f"\n== Round: {round} ==" 
        matchs:dict[str,"Match"] = self._matchs[tournament_id]

        stm = select(Games).where(Games.tournament_id == tournament_id)
        
        with Connection() as conn:
            games = conn.execute(stm).all()
            pass
        
        for _,match in matchs.items():
            text = ""
            if match.round == round:
                match match.result:
                    case MatchResult.DRAW:
                        text = "DRAW      : "

                    case MatchResult.WHITE:
                        text = "White won : "

                    case MatchResult.BLACK:
                        text = "Black won : "
                text = f"  {text} {players_info[match.white_player_id]}(W) Vs {players_info[match.black_player_id]}(B)"
                
                result += f"{match if text =="" else f"\n{text}"}"

        return result

