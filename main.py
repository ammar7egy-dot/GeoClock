import sys

from PySide6.QtWidgets import QApplication

from ui.main_window import MainWindow
from ui.splash_screen import SplashScreen


def main():
    app = QApplication(sys.argv)

    window = MainWindow()

    def show_main_window():
        window.show()

    splash = SplashScreen(show_main_window)
    splash.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()