from PyQt6.QtWidgets import QMainWindow, QStackedWidget, QWidget, QVBoxLayout, QPushButton
from PyQt6.QtCore import Qt

from ui.calendar_panel import CalendarPanel
from ui.editor_panel import EditorPanel
from ui.file_panel import FilePanel


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Daily Logger")
        self.resize(1200, 800)

        self.stack = QStackedWidget()

        # --------- CALENDAR VIEW ---------
        self.calendar_page = CalendarPanel(self)

        # --------- EDITOR VIEW ---------
        self.editor_page = QWidget()
        layout = QVBoxLayout()

        self.back_btn = QPushButton("← Back to Calendar")
        self.back_btn.clicked.connect(self.go_back)
        layout.addWidget(self.back_btn)

        self.editor = EditorPanel(self)
        self.files = FilePanel(self)

        layout.addWidget(self.editor)
        layout.addWidget(self.files)

        self.editor_page.setLayout(layout)

        # --------- STACK ---------
        self.stack.addWidget(self.calendar_page)
        self.stack.addWidget(self.editor_page)

        self.setCentralWidget(self.stack)

    def set_date(self, date_str):
        self.editor.set_date(date_str)
        self.files.set_date(date_str)

        self.stack.setCurrentWidget(self.editor_page)

    def go_back(self):
        self.stack.setCurrentWidget(self.calendar_page)