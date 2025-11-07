from PySide6.QtWidgets import QApplication
from app_controllers.main_controller import MainController
import sys

if __name__ == "__main__":
    app = QApplication(sys.argv)
    controller = MainController()  # vytvorí MainWindow a pripojí view
    controller.show()
    sys.exit(app.exec())
