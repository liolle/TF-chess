from datetime import date
from enum import Enum
from chess import *

class Gender(Enum):
    man=1
    woman=2
    other=3

class Player:
    _username:str
    _email:str
    _birth_date:date
    _gender:Gender
    _elo:int
    _id:int

    MAX_ELO = 3000

    #Getters
    @property
    def id(self) -> int:
        return self._id

    @property
    def username(self):
        return self._username

    @property
    def email(self):
        return self._email

    @property
    def birth_date(self):
        return self._birth_date

    @property
    def gender(self):
        return self._gender

    @property
    def elo(self):
        return self._elo

    @property
    def age(self)->int:
        """Calculate age based on current date"""
        today = date.today()
        age = today.year - self._birth_date.year
        
        if (today.month, today.day) < (self._birth_date.month, self._birth_date.day):
            age -= 1
        
        return age



    #Setter
    @elo.setter
    def elo(self,elo):
        self._elo = max(0,min(elo,Player.MAX_ELO))

    @id.setter
    def id(self,id):
        self._id = id

    def __init__(self,username:str,email:str,birth_date:date,gender:Gender,elo=1200) -> None:
        self._username = username
        self._email = email
        self._birth_date = birth_date
        self._gender = gender
        self.elo = elo
        self._id = 0 

    def __str__(self) -> str:
        return f"{self.username} : {self.elo}"

    def __repr__(self) -> str:
        return self.__str__() 


