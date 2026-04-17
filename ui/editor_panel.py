from PyQt6.QtWidgets import QWidget, QVBoxLayout, QPushButton, QTextEdit, QLabel, QHBoxLayout
from PyQt6.QtCore import Qt
from core.file_manager import read_note, save_note, ensure_day


class EditorPanel(QWidget):
    def __init__(self, main_window):
        super().__init__()

        self.current_date = None

        layout = QVBoxLayout()

        # -------- TITLE --------
        self.title = QLabel("📅 Select a date")
        self.title.setStyleSheet("font-size: 16px; font-weight: bold;")
        layout.addWidget(self.title)

        # -------- TEXT EDITOR --------
        self.editor = QTextEdit()
        self.editor.setPlaceholderText("Select a date to start writing...")
        self.editor.setEnabled(False)
        layout.addWidget(self.editor)

        # -------- SAVE BUTTON --------
        btn_layout = QHBoxLayout()
        btn_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.save_btn = QPushButton("Save")
        self.save_btn.setObjectName("saveBtn")
        self.save_btn.setEnabled(False)
        self.save_btn.setFixedWidth(140)
        self.save_btn.clicked.connect(self.save_note)

        btn_layout.addWidget(self.save_btn)
        layout.addLayout(btn_layout)

        self.setLayout(layout)

        # -------- STYLES --------
        self.setStyleSheet("""
        QPushButton {
            background-color: #2d2d2d;
            color: #e6e6e6;
            border: 1px solid #444;
            border-radius: 6px;
            padding: 6px 12px;
        }

        QPushButton:hover {
            background-color: #3a3a3a;
        }

        QPushButton:pressed {
            background-color: #1f1f1f;
        }

        QPushButton#saveBtn {
            background-color: #2563eb;
            color: white;
        }
        """)

    def set_date(self, date_str):
        self.current_date = date_str

        self.title.setText(f"📅 {date_str}")
        self.editor.setEnabled(True)
        self.save_btn.setEnabled(True)

        ensure_day(date_str)
        self.editor.setText(read_note(date_str))

    def save_note(self):
        if self.current_date:
            save_note(self.current_date, self.editor.toPlainText())