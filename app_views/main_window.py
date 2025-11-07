from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QHBoxLayout, QPushButton, QVBoxLayout, QLabel, QGraphicsBlurEffect, QStackedWidget
from PySide6.QtCore import Qt, QSize
from PySide6.QtGui import QPixmap, QCursor, QIcon
import sys

from app_views.home_view import HomeView


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Stomped")
        self.setGeometry(100, 100, 1200, 800)

        main_widget = QWidget()
        self.setCentralWidget(main_widget)

        self.main_layout = QVBoxLayout(main_widget)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)

        self.top_bar = QWidget()
        self.top_bar.setFixedHeight(60)
        self.top_bar.setStyleSheet("background-color: #020203")
        self.main_layout.addWidget(self.top_bar)

        self.top_layout = QHBoxLayout(self.top_bar)
        self.top_layout.setContentsMargins(0, 0, 0, 0)
        self.top_layout.setSpacing(0)

        self.home_btn = QPushButton("Home")
        self.tricks_btn = QPushButton("Tricks")
        self.sessions_btn = QPushButton("Sessions")
        self.profile_btn = QPushButton("Profile")
        self.switch_profile_btn = QPushButton("Switch Profile")
        self.power_off_btn = QPushButton()
        self.power_off_btn.setIcon(QIcon("assets/power_off.png"))
        self.power_off_btn.setIconSize(QSize(50, 50))

        buttons = [self.home_btn, self.tricks_btn, self.sessions_btn, self.profile_btn, self.switch_profile_btn, self.power_off_btn]

        for i, btn in enumerate(buttons):
            base_color = "#0d0d0f" if i % 2 == 0 else "#151414"
            btn.setFixedHeight(60)
            btn.setCursor(Qt.PointingHandCursor) 
            btn.setStyleSheet(f"""
                QPushButton {{
                    background-color: {base_color};
                    color: #dad9db;
                    font-size: 25px;
                    border: 0px;
                    
                }}
                QPushButton:hover {{
                    background-color: #515052;
                    font-size: 30px;
                    border-radius: 5px;
                    color: #d2acff;  /* alternate: #e0c97f   */         
                              
                }}
            """)
            self.top_layout.addWidget(btn)
        
         # ===== CONTENT AREA =====
        self.stack = QStackedWidget()
        self.main_layout.addWidget(self.stack)
        

        # Views
        self.home_view = HomeView()

        self.stack.addWidget(self.home_view)

    