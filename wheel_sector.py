import sector_type


class WheelSector:
    def __init__(self, label: str, sec_type: enumerate(sector_type.SectorType), start_degree, end_degree):
        self.label = label
        self.sec_type = sec_type
        self.start_degree = start_degree
        self.end_degree = end_degree
