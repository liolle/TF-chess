class RangeExeption(Exception):
    def __init__(self, *args: object) -> None:
        super().__init__(*args)

class IntRange:
    _min:int
    _max:int

    @property
    def min(self):
        return self._min

    @property
    def max(self):
        return self._max

    # Setters
    @max.setter
    def max(self,max:int):
        if max< self.min:
            raise RangeExeption(f"Invalid range: {self._min},{max}")
        self._max = max


    def __init__(self,min:int=0,max:int=0) -> None:
        self._min =min
        self.max = max
        pass

    def __str__(self) -> str:
        return f"{self.min},{self.max}"

    def __repr__(self) -> str:
        return self.__str__()
    
    def contains(self,value:int):
        return self.min <= value <= self.max
    
