import sys
from PyQt6.QtWidgets import QApplication, QLabel
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont

app = QApplication(sys.argv)

# Create a label
cat_label = QLabel("🐈")
cat_label.setFont(QFont("Arial", 80))
cat_label.setStyleSheet("background: transparent;")

# Make the window frameless, transparent, and keep it on top
cat_label.setWindowFlags(
    Qt.WindowType.FramelessWindowHint | 
    Qt.WindowType.WindowStaysOnTopHint | 
    Qt.WindowType.Tool
)
cat_label.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

# This puts him all the way to the right side, sitting right on the dock
x_pos = screen.width() - 200  
y_pos = screen.height() - 120 # This puts him all the way to the right side, sitting right on the dock

cat_label.show()
sys.exit(app.exec())
