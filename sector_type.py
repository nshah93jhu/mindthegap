from enum import Enum, auto


class SectorType(Enum):
    LOSE_TURN = auto()
    FREE_SPIN = auto()
    BANKRUPT = auto()
    PLAYERS_CHOICE = auto()
    OPPONENTS_CHOICE = auto()
    CATEGORY = auto()
