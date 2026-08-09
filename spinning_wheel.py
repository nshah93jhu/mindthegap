import random

import game_state
import sector_type
import wheel_sector


MAP_LABEL_TO_TYPE = {
    "Lose\nTurn": sector_type.SectorType.LOSE_TURN,
    "Free\nSpin": sector_type.SectorType.FREE_SPIN,
    "Bankrupt": sector_type.SectorType.BANKRUPT,
    "Player's\nChoice": sector_type.SectorType.PLAYERS_CHOICE,
    "Opponent's\nChoice": sector_type.SectorType.OPPONENTS_CHOICE,
}


# import category
def initialize_sectors(labels: list):
    sectors = []
    sector_size = 360 / len(labels)
    for i, label in enumerate(labels):
        sec_type = MAP_LABEL_TO_TYPE.get(label, sector_type.SectorType.CATEGORY)
        if sec_type == sector_type.SectorType.CATEGORY:
            num = "".join(filter(str.isdigit, label))
            sector_label = f"Category {num}"
        else:
            sector_label = label
        sectors.append(wheel_sector.WheelSector(
            label=sector_label,
            sec_type=sec_type,
            start_degree=i * sector_size,
            end_degree=(i + 1) * sector_size,
        ))
    return sectors


class SpinningWheel:
    #    def __init__(self, categories: list):
    def __init__(self):
        self.sectors = []

    def rebuild_sectors(self, labels: list):
        self.sectors = initialize_sectors(labels)

    def get_spin_result(self):
        sector_size = 32.8
        random_sector = random.randint(0, len(self.sectors) - 1)
        selected_sector = self.sectors[random_sector]
        return selected_sector

    def spin(self):
        return self.get_spin_result()

    @property
    def get_sectors(self):
        return self.sectors
