from enum import Enum
from chess import IntRange,Player,Gender
from datetime import date
from chess.utils import generate_id

class TournamentStatus(Enum):
    WAITING=0
    IN_PROGESS=1
    COMPLETED=2

class TournamentCategory(Enum):
    JUNIOR=0
    SENIOR=1
    VETERAN=2

class TournamentException(Exception):
    def __init__(self, *args: object) -> None:
        super().__init__(*args)

class Tournament:
    _name:str
    _location:str
    _size:int
    _round:int
    _id:str

    _capacity:IntRange
    _elo_requirement:IntRange
    _status:TournamentStatus
    _category:TournamentCategory

    # Getters
    @property
    def id(self) -> str:
        return self._id

    @property
    def name(self) -> str:
        return self._name

    @property
    def location(self) -> str:
        return self._location

    @property
    def size(self) -> int:
        return self._size

    @property
    def round(self) -> int:
        return self._round

    @property
    def capacity(self) -> IntRange:
        return self._capacity

    @property
    def elo_requirement(self) -> IntRange:
        return self._elo_requirement

    @property
    def status(self) -> TournamentStatus:
        return self._status

    @property
    def category(self) -> TournamentCategory:
        return self._category

    @property
    def is_open(self):
        return self.status == TournamentStatus.WAITING and self.size< self.capacity.max

    @property
    def woman_only(self):
        return self._woman_only
    
    # Setters
    @elo_requirement.setter
    def elo_requirement(self,elo_requirement:IntRange):
        if elo_requirement.min <0 or elo_requirement.max>3000:
            raise TournamentException(f"Invalide elo range requirement: {elo_requirement}")

        self._elo_requirement = elo_requirement 

    @name.setter
    def name(self,name):
        if name == "":
            raise TournamentException(f"Invalide tournament name:{name}")

        self._name = name

    @location.setter
    def location(self,location):
        if location == "":
            raise TournamentException(f"Invalide tournament location:{location}")

        self._location = location

    @capacity.setter
    def capacity(self,capacity:IntRange):
        if capacity.min <Tournament.MIN_SIZE or capacity.max > Tournament.MAX_SIZE:
            raise TournamentException(f"Invalide tournament capacity: {capacity}")

        self._capacity = capacity

    @size.setter
    def size(self,size:int):
        if not size <= self.capacity.max:
            return
        self._size = size

    @round.setter
    def round(self,round:int):
        self._round = round

    def __init__(self,name:str,location:str,capacity:IntRange,category:TournamentCategory, elo_requirement=IntRange(0,3000), woman_only = False) -> None:

        self.elo_requirement = elo_requirement
        self.name = name
        self.location = location
        self.capacity = capacity
        self._category = category
        self._round = 0
        self._size = 0
        self._status = TournamentStatus.WAITING
        self._id = generate_id(prefix="TNM")
        self._woman_only = woman_only

    def __str__(self) -> str:
        name_location =f"{self.name}, {self.location}" 
        elo = f"[{self.elo_requirement}] {self.size}/{self.capacity.max}"
        status = f"{f"Round:{self.round}" if not self.is_open else f"| {self.capacity.max - self.size} places left"}" 
        return f"{name_location} : {elo} {status}"

    def __repr__(self) -> str:
        return self.__str__()

    def can_register_player(self,player:Player)->bool:
        if not self.is_open :
            return False

        if self.woman_only and player.gender == Gender.MALE:
            return False

        match self.category:
            case TournamentCategory.JUNIOR:
                if player.age >= 18:
                    return False
            case TournamentCategory.SENIOR:
                if player.age >= 60:
                    return False

        if not self.elo_requirement.contains(player.elo):
            return False
        
        return True

    def is_fiting_filter(self,options:dict[str,str])->bool:

        for key,val in options.items():
            ky = key.upper()
            match ky:
                case "NAME":
                    v1 = val.upper()
                    name = self.name.upper()
                    if val != "" and v1 not in name:
                        return False

                case "ID":
                    name = self.name.upper()
                    if self.id != val:
                        return False

                case "LOCATION":
                    v1 = val.upper()
                    location = self.location.upper()
                    if val != "" and v1 not in location:
                        return False

                case "CATEGORY":
                    v = val.upper()
                    if self.category.name != v:
                        return False
                case "STATUS":
                    v = val.upper()
                    if self.status.name != v:
                        return False

        return True


    def start(self)->bool:
        if self.status != TournamentStatus.WAITING:
            return False

        if self.size < self.capacity.min:
            return False
        
        self._status = TournamentStatus.IN_PROGESS
        
        return True

    MAX_SIZE = 32
    MIN_SIZE = 2
