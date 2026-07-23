class Player:
    def __init__(self, name: str):
        self.__name = name
        self.__score = 0    
        self.__token = 0

    def update_score(self, integer: int):
        self.__score += integer

    def update_token(self, integer: int):
        self.__token += integer

    def get_token(self) -> int:
        return self.__token

    def get_score(self) -> int:
        return self.__score

    def declare_bankruptcy(self):
        self.__score = 0

    def get_name(self) -> str:
        return self.__name