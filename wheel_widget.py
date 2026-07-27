import math
from PyQt5.QtWidgets import QWidget, QLabel, QGraphicsRotation
from PyQt5.QtGui import QPainter, QColor, QPen, QFont
from PyQt5.QtCore import Qt, QRect, QPropertyAnimation, QEasingCurve, QTimer, QElapsedTimer


class WheelWidget(QWidget):
    SECTOR_LABELS = [
        "Lose\nTurn", "Free\nSpin", "Player's\nChoice", "Opponent's\nChoice", "Bankrupt",
        "Category1", "Category2", "Category3", "Category4", "Category5", "Category6",
    ]
    SECTOR_COLORS = [
        QColor(220, 50, 50),  # red
        QColor(50, 150, 220),  # blue
        QColor(50, 190, 50),  # green
        QColor(240, 180, 0),  # yellow
        QColor(170, 50, 220),  # purple
        QColor(240, 120, 0),  # orange
        QColor(0, 175, 175),  # teal
        QColor(220, 75, 145),  # pink
        QColor(95, 175, 50),  # lime
        QColor(50, 95, 210),  # navy
        QColor(195, 95, 45),  # brown
    ]

    def __init__(self, parent=None):
        super().__init__(parent)
        self.num_sectors = 11
        self.rotation_angle = 0.0  # degrees; animate by changing this and calling update()

        self.elapsed_timer = QElapsedTimer()
        self.wheel_start_degree = None
        self.wheel_stop_degree = None

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.rotate_wheel)

    def start_rotation(self, wheel_start_degree: int, wheel_stop_degree: int):
        self.wheel_start_degree = wheel_start_degree
        self.wheel_stop_degree = wheel_stop_degree
        self.elapsed_timer.start()
        self.timer.start(16)

    #        QTimer.singleShot(3000, lambda: self.stop_rotation(wheel_start_degree, wheel_stop_degree))

    def rotate_wheel(self):
        self.rotation_angle = (self.rotation_angle + 5) % 360
        self.update()  # Request redrawing

        time_passed = self.elapsed_timer.elapsed() >= 3000
        if time_passed and self.wheel_start_degree < self.rotation_angle < self.wheel_stop_degree:
            self.timer.stop()

    def stop_rotation(self, wheel_start_degree: int, wheel_stop_degree: int):
        self.timer.stop()
        while wheel_start_degree < self.rotation_angle < wheel_stop_degree:
            self.rotation_angle = (self.rotation_angle - 5) % 360
            self.update()  # Request redrawing

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        side = min(self.width(), self.height()) - 10
        ox = (self.width() - side) // 2
        oy = (self.height() - side) // 2
        rect = QRect(ox, oy, side, side)

        sector_angle = 360.0 / self.num_sectors

        # Draw sectors
        for i in range(self.num_sectors):
            start = int((self.rotation_angle + i * sector_angle) * 16)
            span = int(sector_angle * 16)
            painter.setBrush(self.SECTOR_COLORS[i % len(self.SECTOR_COLORS)])
            painter.setPen(QPen(Qt.white, 2))
            painter.drawPie(rect, start, span)

        # Draw labels
        font = QFont("Trebuchet MS", 11)
        painter.setFont(font)
        cx = self.width() / 2.0
        cy = self.height() / 2.0
        label_r = (side / 2.0) * 0.65

        for i in range(self.num_sectors):
            mid_deg = self.rotation_angle + (i + 0.5) * sector_angle
            mid_rad = math.radians(mid_deg)
            lx = cx + label_r * math.cos(mid_rad)
            ly = cy - label_r * math.sin(mid_rad)

            painter.save()
            painter.translate(lx, ly)
            painter.rotate(-mid_deg)
            painter.setPen(Qt.white)
            painter.drawText(QRect(-44, -16, 88, 32), Qt.AlignCenter, self.SECTOR_LABELS[i])
            painter.restore()

        # Center hub
        hub_r = max(side // 14, 6)
        painter.setBrush(QColor(25, 25, 25))
        painter.setPen(Qt.NoPen)
        painter.drawEllipse(int(cx - hub_r), int(cy - hub_r), hub_r * 2, hub_r * 2)

    def sector_bounds(self, index):
        sector_angle = 360.0 / self.num_sectors
        start = (self.rotation_angle + index * sector_angle) % 360
        end = (self.rotation_angle + (index + 1) * sector_angle) % 360
        return start, end
