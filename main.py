import sys
import pandas as pd
from PyQt5.QtWidgets import QApplication, QWidget, QHBoxLayout, QVBoxLayout, QLabel, QTextEdit, QScrollArea, QCheckBox
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QFontMetrics
from PyQt5.QtWidgets import QPushButton

def toggle_col(state, text_box, header_label):
    if state == Qt.Checked:
        text_box.setStyleSheet("""
            QFrame {
                border: 2px solid #4CAF50;
                border-radius: 4px;
                padding: 10px;
            }
        """)
        header_label.setStyleSheet("color: #4CAF50;")
    else:
        text_box.setStyleSheet("""
            QFrame {
                border: 2px solid #CCCCCC;
                border-radius: 4px;
                padding: 10px;
            }
        """)
        header_label.setStyleSheet("")

def clean_data():
    for column_name in df.columns:
        if column_name in checkboxes:
            if checkboxes[column_name].isChecked():
                # Upper Case
                df[column_name] = df[column_name].astype(str).str.strip().str.upper()
                print(f"Selezione Modificata in maiuscolo: {column_name}")

                
                # Update View
                if column_name in text_boxes:
                    nuovo_testo = "\n".join(df[column_name].astype(str))
                    text_boxes[column_name].setPlainText(nuovo_testo)

                

app = QApplication(sys.argv)

container = QWidget()
container.setWindowTitle("Data Cleaner")
container.resize(800, 600)

scroll_area = QScrollArea()
scroll_area.setWidgetResizable(True)
scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded)
scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)

scroll_content = QWidget()
layout = QHBoxLayout(scroll_content)
scroll_area.setWidget(scroll_content)

main_layout = QVBoxLayout()
main_layout.setContentsMargins(0, 0, 0, 0)
main_layout.addWidget(scroll_area)

buttons_layout = QHBoxLayout()

btn_clean = QPushButton("Clean Data")
btn_exp = QPushButton("Export CSV")

btn_clean.setEnabled(False)

btn_clean.setMaximumWidth(150)
btn_exp.setMaximumWidth(150)

buttons_layout.addWidget(btn_clean)
buttons_layout.addWidget(btn_exp)

main_layout.addLayout(buttons_layout)


file_path = 'students_data.csv'

try:
    df = pd.read_csv(file_path)
except Exception as e:
    print(f"Error reading CSV: {e}")
    sys.exit(1)

checkboxes = {}
text_boxes = {}

for column_name in df.columns:

    is_any_cheked = any(cb.isChecked() for cb in checkboxes.values())
    if is_any_cheked == True:
        btn_clean.setEnabled(True)

    column_text = "\n".join(df[column_name].astype(str))
    column_container = QVBoxLayout()

    checkbox = QCheckBox()
    checkbox_layout = QHBoxLayout()
    checkbox_layout.setAlignment(Qt.AlignCenter)
    checkbox_layout.addWidget(checkbox)
    column_container.addLayout(checkbox_layout)

    checkboxes[column_name] = checkbox

    header = QLabel(str(column_name))
    header.setAlignment(Qt.AlignCenter)
    header.setWordWrap(True)

    header_font = QFont()
    header_font.setBold(True)
    header_font.setPointSize(14)
    content_font = QFont()
    content_font.setPointSize(10) 
    header.setFont(header_font)

    column_container.addWidget(header)


    col_box = QTextEdit()
    col_box.setPlainText(column_text)
    col_box.setReadOnly(True)
    col_box.setAlignment(Qt.AlignTop | Qt.AlignLeft)
    col_box.setLineWrapMode(QTextEdit.NoWrap)
    
    text_boxes[column_name] = col_box

    col_box.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
    col_box.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
    col_box.horizontalScrollBar().setDisabled(True)
    col_box.verticalScrollBar().setDisabled(True)

    col_box.setStyleSheet("""
    QFrame {
            border: 2px solid #CCCCCC;
            border-radius: 4px;
            padding: 10px;
        }
    """)
    checkbox.stateChanged.connect(lambda state, box=col_box, lbl=header: toggle_col(state, box, lbl))
    checkbox.stateChanged.connect(lambda: btn_clean.setEnabled(any(cb.isChecked() for cb in checkboxes.values())))

    column_container.addWidget(col_box)

    col_box.setFont(content_font)
    fm_header = QFontMetrics(header_font)
    fm_content = QFontMetrics(content_font)
    
    # Calcolo Larghezza
    max_width = 0 
    row_strings = df[column_name].astype(str).tolist()
    for row in row_strings:
        max_width = max(max_width, fm_content.horizontalAdvance(row))
    if max_width == 0:
        max_width = 40
    col_box.setMinimumWidth(max_width + 45)
    
    # Calcolo Altezza Dinamica in base alle righe di testo
    line_height = fm_content.lineSpacing()
    num_rows = len(row_strings) if row_strings else 1
    calculated_height = (line_height * num_rows) + 30
    col_box.setMinimumHeight(calculated_height)

    layout.addLayout(column_container)

btn_clean.clicked.connect(clean_data)
# ALLA FINE: Applichiamo il layout al contenitore principale prima di mostrarlo
container.setLayout(main_layout)

container.show()
sys.exit(app.exec_())
