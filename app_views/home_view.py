from PySide6.QtWidgets import QWidget, QVBoxLayout, QPushButton
from PySide6.QtCore import Qt

class HomeView(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)
        layout.setAlignment(Qt.AlignCenter)

        self.create_session_btn = QPushButton("Create Session")
        self.create_session_btn.setFixedSize(250, 80)
        self.create_session_btn.setStyleSheet("""
            QPushButton {
                background-color: #3b3b3b;
                color: white;
                font-size: 24px;                                                            
                border-radius: 10px;                              
            }
            QPushButton:hover {
                background-color: #515052;
                color: #d2acff;                                                                   
            }
        """)

        layout.addWidget(self.create_session_btn)
