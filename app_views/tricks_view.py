from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QHBoxLayout, QComboBox, QLineEdit, QPushButton, QFrame, QCheckBox, QSlider, QGridLayout
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap
from PySide6.QtWebEngineWidgets import QWebEngineView
from PySide6.QtWebEngineCore import QWebEngineProfile, QWebEnginePage

class TricksView(QWidget):
    def __init__(self):
        super().__init__()
        
        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0,)


        # Left Panel with filters
        filter_layout =QVBoxLayout()

        # Label style
        label_style = "color: white; font-weight: bold; margin-top: 5px; font-size: 25px;"

        # === Difficulty checkboxes ===
        label = QLabel("Difficulty:")
        label.setStyleSheet(label_style)
        filter_layout.addWidget(label)

        self.difficulty_beginner = QCheckBox("Beginner")
        self.difficulty_intermediate = QCheckBox("Intermediate")
        self.difficulty_advanced = QCheckBox("Advanced")

        for cb in [self.difficulty_beginner, self.difficulty_intermediate, self.difficulty_advanced]:
            cb.setStyleSheet("""
                QCheckBox {
                    color: white;
                    spacing: 8px;
                    font-size: 20px;
                }
                QCheckBox::indicator {
                    width: 20px;
                    height: 20px;
                    border-radius: 4px;
                    border: 2px solid #d2acff;
                    background-color: #222;
                }
                QCheckBox::indicator:checked {
                    background-color: #7A26E0;
                }
                QCheckBox::indicator:hover {
                    border: 2px solid #7A26E0;
                    width: 22px;
                    height: 22px;
                    font-size: 22px;
                }
            """)
            filter_layout.addWidget(cb)
        

        # === Learning state checkboxes ===
        label = QLabel("Learning State:")
        label.setStyleSheet(label_style)
        filter_layout.addWidget(label)

        self.state_learned = QCheckBox("Learned")
        self.state_not_learned = QCheckBox("Not Learned")

        for cb in [self.state_learned, self.state_not_learned]:
            cb.setStyleSheet("""
                QCheckBox {
                    color: white;
                    spacing: 8px;
                    font-size: 20px;
                }
                QCheckBox::indicator {
                    width: 20px;
                    height: 20px;
                    border-radius: 4px;
                    border: 2px solid #d2acff;
                    background-color: #222;
                }
                QCheckBox::indicator:checked {
                    background-color: #7A26E0;
                }
                QCheckBox::indicator:hover {
                    border: 2px solid #7A26E0;
                    width: 22px;
                    height: 22px;
                    font-size: 22px;
                }
            """)
            filter_layout.addWidget(cb)


        # === Category checkboxes ===
        label = QLabel("Category:")
        label.setStyleSheet(label_style)
        filter_layout.addWidget(label)

        self.category_rotations = QCheckBox("Rotations")
        self.category_grabs = QCheckBox("Grabs")

        for cb in [self.category_grabs, self.category_rotations]:
            cb.setStyleSheet("""
                QCheckBox {
                    color: white;
                    spacing: 8px;
                    font-size: 20px;
                }
                QCheckBox::indicator {
                    width: 20px;
                    height: 20px;
                    border-radius: 4px;
                    border: 2px solid #d2acff;
                    background-color: #222;
                }
                QCheckBox::indicator:checked {
                    background-color: #7A26E0;
                }
                QCheckBox::indicator:hover {
                    border: 2px solid #7A26E0;
                    width: 22px;
                    height: 22px;
                    font-size: 22px;
                }
            """)
            filter_layout.addWidget(cb)
        

        # === Subfilter pre Grabs ===
        self.grabs_subfilter_layout = QVBoxLayout()
        filter_layout.addLayout(self.grabs_subfilter_layout)

        self.grab_safety = QCheckBox("Safety")
        self.grab_mute = QCheckBox("Mute")
        self.grab_japan = QCheckBox("Japan")
        self.grab_truckdriver = QCheckBox("Truckdriver")

        for cb in [self.grab_safety, self.grab_mute, self.grab_japan, self.grab_truckdriver]:
            cb.setStyleSheet("""
                QCheckBox {
                    color: white;
                    spacing: 8px;
                    font-size: 18px;
                }
                QCheckBox::indicator {
                    width: 16px;
                    height: 16px;
                    border-radius: 4px;
                    border: 2px solid #d2acff;
                    background-color: #222;
                }
                QCheckBox::indicator:checked {
                    background-color: #7A26E0;
                }
                QCheckBox::indicator:hover {
                    border: 2px solid #7A26E0;
                    width: 18px;
                    height: 18px;
                }
            """)
            self.grabs_subfilter_layout.addWidget(cb)
            cb.setVisible(False)  # skryté na začiatku
        
        # === Subfilter pre Rotations ===
        self.rotations_subfilter_layout = QVBoxLayout()
        filter_layout.addLayout(self.rotations_subfilter_layout)

        self.rotation_cork = QCheckBox("Cork")
        self.rotation_rodeo = QCheckBox("Rodeo")
        self.rotation_flatspin = QCheckBox("Flatspin")

        for cb in [self.rotation_cork, self.rotation_rodeo, self.rotation_flatspin]:
            cb.setStyleSheet("""
                QCheckBox {
                    color: white;
                    spacing: 8px;
                    font-size: 18px;
                }
                QCheckBox::indicator {
                    width: 16px;
                    height: 16px;
                    border-radius: 4px;
                    border: 2px solid #d2acff;
                    background-color: #222;
                }
                QCheckBox::indicator:checked {
                    background-color: #7A26E0;
                }
                QCheckBox::indicator:hover {
                    border: 2px solid #7A26E0;
                    width: 18px;
                    height: 18px;
                }
            """)
            self.rotations_subfilter_layout.addWidget(cb)
            cb.setVisible(False)  # skryté na začiatku

        # Signal pre zmenu kategórie
        self.category_grabs.stateChanged.connect(self.update_subfilters)
        self.category_rotations.stateChanged.connect(self.update_subfilters)

        

        # Right Panel with tricks
        self.tricks_area = QFrame()
        self.tricks_area.setStyleSheet("background-color: #404040;")
        self.tricks_layout = QGridLayout(self.tricks_area)
        self.tricks_layout.setSpacing(10)
        self.tricks_layout.setContentsMargins(10, 10, 10, 10)


        # Add panels to main layout
        main_layout.addLayout(filter_layout, 1)
        main_layout.addWidget(self.tricks_area, 3)


        # Add Test Tricks
        self.add_trick("Cork 720", "app_views/mute_icon.png", 0, 0)
        self.add_trick("Rodeo 540", "app_views/mute_icon.png", 0, 1)
        self.add_trick("Mute Grab", "app_views/mute_icon.png", 0, 2)
        self.add_trick("Japan Grab", "app_views/mute_icon.png", 1, 0)
        self.add_trick("Cork 540", "app_views/mute_icon.png", 1, 1)
        self.add_trick("Rodeo 360", "app_views/mute_icon.png", 1, 2)
        self.add_trick("Safety Grab", "app_views/mute_icon.png", 2, 0)
        self.add_trick("Flat 360", "app_views/mute_icon.png", 2, 1)
        self.add_trick("Truckdriver Grab", "app_views/mute_icon.png", 2, 2)


    # Funkcia na aplikovanie subfiltra a schovanie druhej casti
    def update_subfilters(self):
        """Toggle visibility of subfilters and category checkboxes."""
        # --- GRABS toggling ---
        if self.category_grabs.isChecked():
            # Show Grabs subfilters
            for cb in [self.grab_safety, self.grab_mute, self.grab_japan, self.grab_truckdriver]:
                cb.setVisible(True)
            # Hide Rotations subfilters and checkbox
            for cb in [self.rotation_cork, self.rotation_rodeo, self.rotation_flatspin]:
                cb.setVisible(False)
            self.category_rotations.setVisible(False)
        else:
            # Hide Grabs subfilters and re-show Rotations checkbox
            for cb in [self.grab_safety, self.grab_mute, self.grab_japan, self.grab_truckdriver]:
                cb.setVisible(False)
                cb.setChecked(False)  # reset stavu
            self.category_rotations.setVisible(True)

        # --- ROTATIONS toggling ---
        if self.category_rotations.isChecked():
            # Show Rotations subfilters
            for cb in [self.rotation_cork, self.rotation_rodeo, self.rotation_flatspin]:
                cb.setVisible(True)
            # Hide Grabs subfilters and checkbox
            for cb in [self.grab_safety, self.grab_mute, self.grab_japan, self.grab_truckdriver]:
                cb.setVisible(False)
            self.category_grabs.setVisible(False)
        else:
            # Hide Rotations subfilters and re-show Grabs checkbox
            for cb in [self.rotation_cork, self.rotation_rodeo, self.rotation_flatspin]:
                cb.setVisible(False)
                cb.setChecked(False)  # reset stavu
            self.category_grabs.setVisible(True)


    def add_trick(self, name, icon_path, row, col):
        # Frame for trick
        trick_frame = QFrame() 
        trick_frame.setStyleSheet("""
            QFrame {
                background-color: #1C1C1C;
                border-radius: 10px;
                border: 2px solid transparent;
            }
        """)
        trick_layout = QVBoxLayout(trick_frame)
        trick_layout.setAlignment(Qt.AlignCenter)

        # Hexagon behind Icon
        size = 180
        icon_pixmap = QPixmap(icon_path)
        hex_pixmap = QPixmap(size, size)
        hex_pixmap.fill(Qt.transparent)

        from PySide6.QtGui import QPainter, QPolygon, QColor, QBrush
        from PySide6.QtCore import QPoint

        painter = QPainter(hex_pixmap)
        painter.setRenderHint(QPainter.Antialiasing)
        painter.setBrush(QBrush(QColor("#C998F6")))
        painter.setPen(Qt.NoPen)
        hexagon = QPolygon([
            QPoint(size * 0.5, 0),
            QPoint(size, size * 0.25),
            QPoint(size, size * 0.75),
            QPoint(size * 0.5, size),
            QPoint(0, size * 0.75),
            QPoint(0, size * 0.25)
        ])
        painter.drawPolygon(hexagon)
        # Draw icon in center
        if not icon_pixmap.isNull():
            scaled_icon = icon_pixmap.scaled(150, 150, Qt.KeepAspectRatio, Qt.SmoothTransformation)
            painter.drawPixmap((size - scaled_icon.width()) // 2, (size - scaled_icon.height()) // 2, scaled_icon)
        painter.end()

        icon_label = QLabel()
        icon_label.setPixmap(hex_pixmap)
        icon_label.setAlignment(Qt.AlignCenter)

        # Title
        name_label = QLabel(name)
        name_label.setStyleSheet("color: white; font-size: 25px;")
        name_label.setAlignment(Qt.AlignCenter)

        trick_layout.addWidget(icon_label)
        trick_layout.addWidget(name_label)

        # Add to grid
        self.tricks_layout.addWidget(trick_frame, row, col)

        trick_frame.mousePressEvent = lambda e: TrickPopup(self, name).show()



class TrickPopup(QWidget):
    def __init__(self, parent, trick_name):
        # ziskame hlavne okno
        main_window = parent.window()
        super().__init__(main_window)

        # Vlastnosti popupu
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.Dialog)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setGeometry(main_window.geometry())  # použijeme geometry, nie rect

        # Polopriehľadné pozadie (overlay)
        self.overlay = QFrame(self)
        self.overlay.setStyleSheet("background-color: rgba(0, 0, 0, 220);")
        self.overlay.setGeometry(self.rect())

        # Centrálny box s obsahom
        self.content = QFrame(self)
        self.content.setStyleSheet("""
            QFrame {
                background-color: #2c2c2c;
                border-radius: 20px;
            }
        """)
        self.content.setFixedSize(600, 600)
        self.content.move(
            (self.width() - self.content.width()) // 2,
            (self.height() - self.content.height()) // 2
        )

        # Layout pre obsah
        layout = QVBoxLayout(self.content)
        layout.setAlignment(Qt.AlignCenter)


        # Názov triku
        name_label = QLabel(trick_name)
        name_label.setStyleSheet("color: white; font-size: 28px; font-weight: bold;")
        name_label.setAlignment(Qt.AlignCenter)

        # Placeholder pre video / text
        details_label = QLabel("🛈 Trick details or YouTube video here")
        details_label.setStyleSheet("color: #ccc; font-size: 18px;")
        details_label.setAlignment(Qt.AlignCenter)

        layout.addWidget(name_label)
        layout.addWidget(details_label)


        # Kliknutím mimo content sa popup zavrie
        self.overlay.mousePressEvent = self.close_on_click

    def close_on_click(self, event):
        """Zatvorí popup, ak klikneš mimo obsahového rámu."""
        pos = event.pos()
        if not self.content.geometry().contains(pos):
            self.close()
    