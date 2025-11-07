from PySide6.QtCore import QObject
from PySide6.QtWidgets import QApplication
from app_views.main_window import MainWindow
from app_views.home_view import HomeView
from app_views.sessions_view import SessionsView, CreateSessionPopup
from app_views.tricks_view import TricksView

class MainController(QObject):
    def __init__(self):
        super().__init__()
        self.window = MainWindow()

        # Initialize Views
        self.home_view = HomeView()
        self.sessions_view = SessionsView()
        self.tricks_view = TricksView()

        # Add views to stack
        self.window.stack.addWidget(self.home_view)
        self.window.stack.addWidget(self.sessions_view)
        self.window.stack.addWidget(self.tricks_view)

        # Connect top bar buttons
        self.window.home_btn.clicked.connect(self.show_home)
        self.window.sessions_btn.clicked.connect(self.show_sessions)
        self.window.tricks_btn.clicked.connect(self.show_tricks)
        self.window.power_off_btn.clicked.connect(self.close_app)

        # Connect HomeView buttons
        self.home_view.create_session_btn.clicked.connect(self.open_create_session_popup)

        # Connect SessionsView button
        self.sessions_view.create_session_btn.clicked.connect(self.open_create_session_popup)

    def show_home(self):
        self.window.stack.setCurrentWidget(self.home_view)

    def show_sessions(self):
        self.window.stack.setCurrentWidget(self.sessions_view)

    def show_tricks(self):
        self.window.stack.setCurrentWidget(self.tricks_view)

    def open_create_session_popup(self):
        # Prepneme sa na SessionsView
        self.show_sessions()
        # Vytvoríme a zobrazíme popup
        self.session_popup = CreateSessionPopup(parent=self.sessions_view)
        self.session_popup.show()

    def show(self):
        self.window.show()

    def close_app(self):
        QApplication.quit()