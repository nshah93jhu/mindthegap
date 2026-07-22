from timer import Timer
from spinning_wheel import SpinningWheel
from game_board import GameBoard
from game_state import GameStates

class Session:
    def __init__(self, fandom_id, players):
        self.__fandom_id = fandom_id
        self.__players = players
        self.__player_count=len(players)
        self.__active_player_index = 0
        self.__active_player = self.__players[self.__active_player_index]
        self.__spin_counter=0
        self.__round_counter=0
        self.__spinning_wheel = SpinningWheel()
        self.__game_board1 = GameBoard()
        self.__game_board2 = GameBoard()
        self.__current_state = GameStates.WAITING_FOR_SPIN
        self.__timer = Timer()




        

  
   