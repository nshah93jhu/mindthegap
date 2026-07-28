import random

import game_state
import sector_type
import wheel_sector


# import category
def initialize_sectors():
    sectors = []
    # must match WheelWidget.num_sectors (5 non-category + 6 category sectors)
    sector_size = 360 / 11
    sector_types = list(sector_type.SectorType)
    for i, sector in enumerate(sector_types):
        if sector != sector_type.SectorType.CATEGORY:
            sector = wheel_sector.WheelSector(
                label=sector.name.replace("_", " ").title(),
                sec_type=sector,
                start_degree=i * sector_size,
                end_degree=(i + 1) * sector_size,
            )
            sectors.append(sector)
    for i in range(0, 6):
        sector = wheel_sector.WheelSector(
            label=f"Category {i+1}",
            sec_type=sector_type.SectorType.CATEGORY,
            start_degree=(i + 5) * sector_size,
            end_degree=(i + 6) * sector_size,
        )
        sectors.append(sector)
    return sectors


class SpinningWheel:
    #    def __init__(self, categories: list):
    def __init__(self):
        self.sectors = initialize_sectors()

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
