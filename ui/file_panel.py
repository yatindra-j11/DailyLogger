from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QListWidget, QPushButton,
    QFileDialog, QLabel, QHBoxLayout
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap, QImageReader
import os
import shutil

from core.file_manager import get_files, get_day_path, delete_file

QImageReader.setAllocationLimit(0)


class FilePanel(QWidget):
    def __init__(self, main_window):
        super().__init__()

        self.current_date = None
        self.current_pixmap = None

        layout = QVBoxLayout()

        # -------- TITLE --------
        self.title = QLabel("📎 Media")
        self.title.setStyleSheet("font-size: 16px; font-weight: bold;")
        layout.addWidget(self.title)

        # -------- FILE LIST --------
        self.list_widget = QListWidget()
        self.list_widget.setEnabled(False)
        self.list_widget.itemClicked.connect(self.preview_file)
        layout.addWidget(self.list_widget)

        # -------- PREVIEW --------
        self.preview = QLabel("Preview will appear here")
        self.preview.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.preview.setScaledContents(False)
        self.preview.setStyleSheet("""
            border: 1px solid #444;
            background-color: #2a2a2a;
            padding: 10px;
        """)
        self.preview.setMinimumHeight(250)
        layout.addWidget(self.preview)

        # -------- CLOSE PREVIEW --------
        close_layout = QHBoxLayout()
        close_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.close_preview_btn = QPushButton("✖ Close Preview")
        self.close_preview_btn.setObjectName("closeBtn")
        self.close_preview_btn.setFixedWidth(160)
        self.close_preview_btn.clicked.connect(self.clear_preview)
        self.close_preview_btn.setVisible(False)

        close_layout.addWidget(self.close_preview_btn)
        layout.addLayout(close_layout)

        # -------- BUTTONS --------
        row_layout = QHBoxLayout()
        row_layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.upload_btn = QPushButton("Upload")
        self.upload_btn.setObjectName("uploadBtn")
        self.upload_btn.setEnabled(False)
        self.upload_btn.setFixedWidth(120)
        self.upload_btn.clicked.connect(self.upload_file)

        self.delete_btn = QPushButton("Delete")
        self.delete_btn.setObjectName("deleteBtn")
        self.delete_btn.setEnabled(False)
        self.delete_btn.setFixedWidth(120)
        self.delete_btn.clicked.connect(self.delete_selected)

        row_layout.addWidget(self.upload_btn)
        row_layout.addSpacing(10)
        row_layout.addWidget(self.delete_btn)

        layout.addLayout(row_layout)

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

        QPushButton#uploadBtn {
            background-color: #16a34a;
            color: white;
        }

        QPushButton#deleteBtn {
            background-color: #dc2626;
            color: white;
        }

        QPushButton#closeBtn {
            background-color: #444;
        }
        """)

        self.setAcceptDrops(True)

    def set_date(self, date_str):
        self.current_date = date_str
        self.list_widget.setEnabled(True)
        self.upload_btn.setEnabled(True)
        self.delete_btn.setEnabled(True)
        self.refresh()

    def refresh(self):
        self.list_widget.clear()
        self.clear_preview()

        if not self.current_date:
            return

        for f in get_files(self.current_date):
            self.list_widget.addItem(f)

    def upload_file(self):
        file, _ = QFileDialog.getOpenFileName()
        if file:
            self.save_file(file)

    def save_file(self, file_path):
        dest = os.path.join(
            get_day_path(self.current_date), "files", os.path.basename(file_path)
        )
        shutil.copy(file_path, dest)
        self.refresh()

    def delete_selected(self):
        item = self.list_widget.currentItem()
        if item:
            delete_file(self.current_date, item.text())
            self.current_pixmap = None
            self.refresh()

    def preview_file(self, item):
        filename = item.text()
        path = os.path.join(get_day_path(self.current_date), "files", filename)

        self.close_preview_btn.setVisible(True)

        if filename.lower().endswith((".png", ".jpg", ".jpeg")):
            pixmap = QPixmap(path)
            if not pixmap.isNull():
                self.current_pixmap = pixmap
                self.update_preview()
        else:
            self.preview.setText(f"No preview available\n{filename}")
            self.current_pixmap = None

    def update_preview(self):
        if self.current_pixmap:
            size = self.preview.size()

            scaled = self.current_pixmap.scaled(
                int(size.width() * 0.9),   # <-- FIX: cast to int
                int(size.height() * 0.9),
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation
            )

            self.preview.setPixmap(scaled)

    def resizeEvent(self, event):
        self.update_preview()
        super().resizeEvent(event)

    def clear_preview(self):
        self.preview.clear()
        self.preview.setText("Preview will appear here")
        self.close_preview_btn.setVisible(False)
        self.list_widget.clearSelection()
        self.current_pixmap = None

    def dragEnterEvent(self, event):
        if event.mimeData().hasUrls():
            event.acceptProposedAction()
            self.setStyleSheet(self.styleSheet() + "border: 2px dashed #4ade80;")

    def dropEvent(self, event):
        self.setStyleSheet(self.styleSheet().replace("border: 2px dashed #4ade80;", ""))

        for url in event.mimeData().urls():
            file_path = url.toLocalFile()
            if os.path.isfile(file_path):
                self.save_file(file_path)