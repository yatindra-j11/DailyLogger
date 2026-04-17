from PyQt6.QtWidgets import QWidget, QVBoxLayout, QCalendarWidget
from PyQt6.QtCore import QDate, Qt
from PyQt6.QtGui import QTextCharFormat, QColor, QFont
import os
from core.file_manager import DATA_DIR


class CalendarPanel(QWidget):
    def __init__(self, main_window):
        super().__init__()

        self.main_window = main_window

        layout = QVBoxLayout()

        self.calendar = QCalendarWidget()
        self.calendar.clicked.connect(self.on_date_selected)

        # Remove week numbers
        self.calendar.setVerticalHeaderFormat(
            QCalendarWidget.VerticalHeaderFormat.NoVerticalHeader
        )

        # ---------- GLOBAL FONT (IMPORTANT) ----------
        font = QFont()
        font.setPointSize(16)  # increase here if needed
        self.calendar.setFont(font)

        # ---------- BASE STYLE ----------
        self.calendar.setStyleSheet("""
            QCalendarWidget {
                background-color: #1e1e1e;
                color: #e0e0e0;
            }
        """)

        layout.addWidget(self.calendar)
        self.setLayout(layout)

        # Apply all styling properly
        self.apply_formats()

    def apply_formats(self):
        #Reset everything
        self.calendar.setDateTextFormat(QDate(), QTextCharFormat())

        # ---------- FORCE GLOBAL TEXT COLOR ----------
        self.calendar.setStyleSheet("""
            QCalendarWidget QWidget {
                color: #e6e6e6;
                font-size: 14px;
            }
        """)

        # ---------- WEEKEND COLOR (ONLY HEADER) ----------
        weekend_format = QTextCharFormat()
        weekend_format.setForeground(QColor("#ff6b6b"))

        self.calendar.setWeekdayTextFormat(Qt.DayOfWeek.Saturday, weekend_format)
        self.calendar.setWeekdayTextFormat(Qt.DayOfWeek.Sunday, weekend_format)

        # ---------- TODAY ----------
        today = QDate.currentDate()

        today_format = QTextCharFormat()
        today_format.setBackground(QColor("#3b82f6"))
        today_format.setForeground(QColor("white"))

        self.calendar.setDateTextFormat(today, today_format)

        # ---------- ENTRY DAYS (SUBTLE UNDERLINE) ----------
        entry_format = QTextCharFormat()
        entry_format.setUnderlineStyle(QTextCharFormat.UnderlineStyle.SingleUnderline)
        entry_format.setUnderlineColor(QColor("#4ade80"))  # soft green

        for year in os.listdir(DATA_DIR):
            year_path = os.path.join(DATA_DIR, year)
            if not os.path.isdir(year_path):
                continue

            for month in os.listdir(year_path):
                month_path = os.path.join(year_path, month)

                for day in os.listdir(month_path):
                    try:
                        date = QDate(int(year), int(month), int(day))

                        if date == today:
                            continue

                        self.calendar.setDateTextFormat(date, entry_format)
                    except:
                        pass

    def on_date_selected(self, qdate: QDate):
        date_str = qdate.toString("yyyy-MM-dd")
        self.main_window.set_date(date_str)