from random import random

import game_state
import sector_type
import wheel_sector
import category_test


# import category
def initialize_sectors():
    sectors = []
    sector_types = list(sector_type.SectorType)
    for sector in enumerate(sector_types):
        if sector != sector_type.SectorType.CATEGORY:
            sector = wheel_sector.WheelSector(
                label=sector[1].name.replace("_", " ").title(),
                sec_type=sector,
                start_degree=180,
                end_degree=270
            )
            sectors.append(sector)
    return sectors


class SpinningWheel:
    # def __init__(self, categories: category_test.Category):
    def __init__(self):
        self.sectors = initialize_sectors()

    def get_spin_result(self, sectors):
        sector_size = 32.8
        random_sector = random.randint(0, len(sectors) - 1)
        selected_sector = self[random_sector]
        return selected_sector

    def spin(self):
        parent_session = super
        if parent_session.current_state == game_state.GameState.WAITING_FOR_SPIN:
            self.__class__.__mro__[2].spin_wheel_anim()
            parent_session.current_state = game_state.GameState.WAITING_FOR_CATEGORY
            result = self.get_spin_result(self.sectors)
            print(result)

    @property
    def get_sectors(self):
        return self.sectors
