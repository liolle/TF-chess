import pytest
from chess import *

@pytest.mark.parametrize("start,end",[
    (0,-1),
    (5,4),
])
def test_invalid_max(start,end):
    with pytest.raises(RangeExeption):
        print(IntRange(start,end))

@pytest.mark.parametrize("start,end,excpected",[
    (0,0,"0,0"),
    (0,1,"0,1"),
    (5,20,"5,20"),
])
def test_valid(start,end,excpected):
    assert IntRange(start,end).__str__() == excpected


