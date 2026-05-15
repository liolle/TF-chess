from enum import Enum
from chess import *

class MatchResult(Enum):
    PLAYING=0
    DRAW=1
    WHITE=2
    BLACK=3


class Match:
    _id:int
    _tournament_id:str
    _white_player_id:str
    _black_player_id:str
    _round:int
    _result:MatchResult

    @property
    def id(self):
        return self._id

    @property
    def tournament_id(self):
        return self._tournament_id


    @property
    def white_player_id(self):
        return self._white_player_id


    @property
    def black_player_id(self):
        return self._black_player_id


    @property
    def round(self):
        return self._round


    @property
    def result(self):
        return self._result

    @result.setter
    def result(self,result:MatchResult):
        if result == MatchResult.PLAYING or self._result != MatchResult.PLAYING:
            return
        self._result = result

    @round.setter
    def round(self,round:int):
        self._round = round
    
    @id.setter
    def id(self, id:int):
        self._id = id

    def __init__(self,tournament_id,white_player_id,black_player_id,round) -> None:
        self._tournament_id = tournament_id
        self._white_player_id = white_player_id
        self._black_player_id = black_player_id
        self._round = round
        self._result = MatchResult.PLAYING
        self._id = 0 

    def __repr__(self) -> str:
        return f"{self.tournament_id} Round:[{self.round}] {self.white_player_id} Vs {self.black_player_id}"


