from PySide6.QtCore import QObject
from PySide6.QtWidgets import QApplication
from app_views.main_window import MainWindow
from app_views.home_view import HomeView
from app_views.sessions_view import SessionsView, CreateSessionPopup
from app_views.tricks_view import TricksView
import model

class MainController(QObject):
    def __init__(self):
        super().__init__()
        self.window = MainWindow()

        # Views
        self.home_view = HomeView()
        self.sessions_view = SessionsView()
        self.tricks_view = TricksView()

        # Add views
        self.window.stack.addWidget(self.home_view)
        self.window.stack.addWidget(self.sessions_view)
        self.window.stack.addWidget(self.tricks_view)

        # Top bar
        self.window.home_btn.clicked.connect(self.show_home)
        self.window.sessions_btn.clicked.connect(self.show_sessions)
        self.window.tricks_btn.clicked.connect(self.show_tricks)
        self.window.power_off_btn.clicked.connect(self.close_app)

        # Buttons
        self.home_view.create_session_btn.clicked.connect(self.open_create_session_popup)
        self.sessions_view.create_session_btn.clicked.connect(self.open_create_session_popup)

        # Load sessions (for now hardcoded "tester")
        self.load_sessions("tester")



    def add_trick_row_controller(self):
        self.session_popup.add_trick_row()

    def show_home(self):
        self.window.stack.setCurrentWidget(self.home_view)

    def show_sessions(self):
        self.window.stack.setCurrentWidget(self.sessions_view)

    def show_tricks(self):
        self.window.stack.setCurrentWidget(self.tricks_view)

    def load_trick_options(self):
        axis_values = model.get_axis_values()
        rotation_values = model.get_rotation_values()
        grab_values = model.get_grab_values()
        return axis_values, rotation_values, grab_values

    def open_create_session_popup(self):
        self.show_sessions()
        self.session_popup = CreateSessionPopup(parent=self.sessions_view)

        # Load values from DB
        axis_values, rotation_values, grab_values = self.load_trick_options()
        self.session_popup.update_axis_combobox(axis_values)
        self.session_popup.update_rotation_combobox(rotation_values)
        self.session_popup.update_grab_combobox(grab_values)

        
        # Tu ešte môžeš pripájať remove_btn signály, ak chceš prístup z controlleru

        self.session_popup.show()
    
    def close_popup_controller(self, event):
        if not self.session_popup.content.geometry().contains(event.pos()):
            self.session_popup.close()


    # Load all sessions and show them
    def load_sessions(self, username="tester"):
        user_id = model.get_user_id(username)
        if not user_id:
            print(f"User '{username}' not found.")
            self.sessions_view.display_sessions([])
            return

        sessions = model.get_sessions_for_user(user_id)
        self.sessions_view.display_sessions(sessions)
        print(f"Loaded {len(sessions)} sessions for '{username}'.")




    def show(self):
        self.window.show()

    def close_app(self):
        QApplication.quit()
