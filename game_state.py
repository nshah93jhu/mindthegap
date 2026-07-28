from enum import Enum, auto

class GameState(Enum):
    WAITING_FOR_SPIN = auto()
    WAITING_FOR_CATEGORY = auto()
    WAITING_FOR_ANSWER = auto()
    TURN_ENDED = auto()
    ROUND_ENDED = auto()
    GAME_OVER = auto()
    ROUND_TRANSITION_PENDING = auto() 