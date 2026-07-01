import sys

from PySide6.QtWidgets import QApplication, QLabel


def main():
    app = QApplication(sys.argv)

    label = QLabel("Atlas Clip Studio\n\nSprint 1 is working!")
    label.resize(500, 250)
    label.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()