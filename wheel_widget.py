import math
import random
from PyQt5.QtWidgets import QWidget, QLabel, QGraphicsRotation
from PyQt5.QtGui import QPainter, QColor, QPen, QFont, QPolygon
from PyQt5.QtCore import Qt, QRect, QPropertyAnimation, QEasingCurve, QTimer, QElapsedTimer, QPoint, pyqtSignal

from audio_controller import AudioPlayer


class WheelWidget(QWidget):
    rotation_finished = pyqtSignal()
    MULTI_SECTOR_LABELS = [
        "Lose\nTurn", "Free\nSpin", "Bankrupt", "Player's\nChoice", "Opponent's\nChoice",
        "Category1", "Category2", "Category3", "Category4", "Category5", "Category6",
    ]

    SINGLE_SECTOR_LABELS = [
        "Bankrupt", "Player's\nChoice", "Bankrupt", "Player's\nChoice", "Player's\nChoice",
        "Category1", "Category2", "Category3", "Category4", "Category5", "Category6",
    ]

    NON_CATEGORY_LABELS = {
        "Lose\nTurn", "Free\nSpin", "Bankrupt", "Player's\nChoice", "Opponent's\nChoice",
    }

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
        self.single_player = False
        self.rotation_angle = 0.0  # degrees; animate by changing this and calling update()

        self.elapsed_timer = QElapsedTimer()
        self.wheel_start_degree = None
        self.wheel_stop_degree = None
        self.audio = None

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.rotate_wheel)

    def start_rotation(self, wheel_start_degree: int, wheel_stop_degree: int, audio: AudioPlayer):
        self.wheel_start_degree = wheel_start_degree
        self.wheel_stop_degree = wheel_stop_degree
        self.audio = audio
        self.elapsed_timer.start()
        self.timer.start(16)

    #        QTimer.singleShot(3000, lambda: self.stop_rotation(wheel_start_degree, wheel_stop_degree))

    def shuffle_label_order(self):
        labels = list(self.SINGLE_SECTOR_LABELS if self.single_player else self.MULTI_SECTOR_LABELS)
        # reset any category slots that were replaced with real names back to placeholders
        cat_counter = 1
        for i, label in enumerate(labels):
            if label not in self.NON_CATEGORY_LABELS:
                labels[i] = f"Category{cat_counter}"
                cat_counter += 1
        random.shuffle(labels)
        if self.single_player:
            self.SINGLE_SECTOR_LABELS = labels
        else:
            self.MULTI_SECTOR_LABELS = labels

    def rotate_wheel(self):
        self.rotation_angle = (self.rotation_angle + 5) % 360
        self.update()  # Request redrawing

        if self.elapsed_timer.elapsed() >= 3000:
            start = self.wheel_start_degree
            stop = self.wheel_stop_degree
            if start <= stop:
                in_range = start < self.rotation_angle < stop
            else:  # wraps around 360 (e.g. 328.8 < x or x < 1.6)
                in_range = self.rotation_angle > start or self.rotation_angle < stop
            if in_range:
                self.audio.stop_spin_audio()
                self.timer.stop()
                self.rotation_finished.emit()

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

        cx = self.width() / 2.0
        cy = self.height() / 2.0
        label_r = (side / 2.0) * 0.70

        for i in range(self.num_sectors):
            mid_deg = self.rotation_angle + (i + 0.5) * sector_angle
            mid_rad = math.radians(mid_deg)
            lx = cx + label_r * math.cos(mid_rad)
            ly = cy - label_r * math.sin(mid_rad)

            if (self.single_player):
                label = self.SINGLE_SECTOR_LABELS[i]
            else:
                label = self.MULTI_SECTOR_LABELS[i]
            font = QFont("Trebuchet MS", 12)
            font.setBold(True)
            painter.setFont(font)

            # Flip text on left half so it's never upside-down
            norm_deg = mid_deg % 360
            rotation = (180 - mid_deg) if 90 < norm_deg < 270 else -mid_deg

            painter.save()
            painter.translate(lx, ly)
            painter.rotate(rotation)
            # Dark shadow offset by 1px
            painter.setPen(QColor(0, 0, 0, 180))
            painter.drawText(QRect(-49, -21, 100, 44), Qt.AlignCenter | Qt.TextWordWrap, label)
            # White text on top
            painter.setPen(Qt.white)
            painter.drawText(QRect(-50, -22, 100, 44), Qt.AlignCenter | Qt.TextWordWrap, label)
            painter.restore()

        # Center hub
        hub_r = max(side // 14, 6)
        painter.setBrush(QColor(25, 25, 25))
        painter.setPen(Qt.NoPen)
        painter.drawEllipse(int(cx - hub_r), int(cy - hub_r), hub_r * 2, hub_r * 2)

        # Fixed pointer at 12 o'clock (does not rotate with wheel)
        ptr_cx = int(cx)
        ptr_base_y = oy - 26   # above the wheel rim
        ptr_tip_y = oy + 18    # points into the wheel
        ptr_half = 20
        pointer = QPolygon([
            QPoint(ptr_cx - ptr_half, ptr_base_y),
            QPoint(ptr_cx + ptr_half, ptr_base_y),
            QPoint(ptr_cx, ptr_tip_y),
        ])
        painter.setBrush(QColor(255, 255, 255))
        painter.setPen(QPen(QColor(50, 50, 50), 2))
        painter.drawPolygon(pointer)

    def sector_bounds(self, index):
        sector_angle = 360.0 / self.num_sectors
        start = (self.rotation_angle + index * sector_angle) % 360
        end = (self.rotation_angle + (index + 1) * sector_angle) % 360
        return start, end

    def set_category_labels(self, category_names: list):
        # category_names: list of 6 strings in board order
        for i, name in enumerate(category_names):
            placeholder = f"Category{i + 1}"
            if self.single_player:
                self.SINGLE_SECTOR_LABELS[self.SINGLE_SECTOR_LABELS.index(placeholder)] = name
            else:
                self.MULTI_SECTOR_LABELS[self.MULTI_SECTOR_LABELS.index(placeholder)] = name
        self.update()