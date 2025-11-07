from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QHBoxLayout, QLineEdit, QDateEdit, QFrame, QScrollArea, QPushButton, QComboBox, QSizePolicy
from PySide6.QtCore import Qt, QDate
from PySide6.QtGui import QFont
import sqlite3

import os
import model

class SessionsView(QWidget):
    def __init__(self):
        super().__init__()
        
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(15)

        header_layout = QVBoxLayout()
        header_layout.setSpacing(20)

        # Main title
        title = QLabel("My Sessions")
        title.setStyleSheet("""
            font-size: 30px;
            font-weight: bold;
        """)

        header_layout.addWidget(title)

        # Filter panel layout
        filter_layout = QHBoxLayout()
        filter_layout.setSpacing(10)

        self.keyword_input = QLineEdit()
        self.keyword_input.setPlaceholderText("Search sessions...")
        self.keyword_input.setFixedWidth(350)
        self.keyword_input.setStyleSheet("""
            background-color: #242323;
            color: solid white;
            border: 1px solid white;
            padding: 5px;
            font-size: 15px;
        """)

        self.date_from = QDateEdit()
        self.date_from.setCalendarPopup(True)
        self.date_from.setDate(QDate.currentDate().addMonths(-1))  # default od pred mesiac
        self.date_from.setStyleSheet("""font-size: 15px;""")
        self.date_to = QDateEdit()
        self.date_to.setCalendarPopup(True)
        self.date_to.setDate(QDate.currentDate())  # default do dnes
        self.date_to.setStyleSheet("""font-size: 15px;""")

        filter_layout.addWidget(self.keyword_input)
        filter_layout.addWidget(QLabel("From:"))
        filter_layout.addWidget(self.date_from)
        filter_layout.addWidget(QLabel("To:"))
        filter_layout.addWidget(self.date_to)
        filter_layout.addStretch()  # posunie filter doľava

        # Create background for filter
        filter_frame = QFrame()
        filter_frame.setLayout(filter_layout)
        filter_frame.setStyleSheet("""
            background-color: #454545;
            border-radius: 12px;
            padding: 6px;                       
        """)

        header_layout.addWidget(filter_frame)


        # Title with number of sessions
        self.subtitle = QLabel("0 Sessions")
        self.subtitle.setStyleSheet("""
            font-size: 25px;
        """)
        header_layout.addWidget(self.subtitle)

        main_layout.addLayout(header_layout)
        main_layout.setAlignment(header_layout, Qt.AlignTop | Qt.AlignLeft)



        # SCROLL AREA FOR SESSIONS
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setStyleSheet("background-color: #2E2E2E; border: none;")
        main_layout.addWidget(scroll_area)

        # Widget with sessions
        self.sessions_container = QWidget()
        self.sessions_layout = QVBoxLayout(self.sessions_container)
        self.sessions_layout.setSpacing(10)
        self.sessions_layout.setContentsMargins(0, 0, 0, 0)
        self.sessions_layout.addStretch()

        scroll_area.setWidget(self.sessions_container)


        # BUTTON FOR NEW SESSION
        button_layout = QHBoxLayout()
        button_layout.addStretch()

        self.create_session_btn = QPushButton("Create Session")
        self.create_session_btn.setStyleSheet("""
            QPushButton {
                background-color: #B183F7;
                color: white;
                font-size: 25px;
                padding: 10px 20px;
                border-radius: 8px;                              
            }                                      
        """)
        self.create_session_btn.setCursor(Qt.PointingHandCursor) 
        button_layout.addWidget(self.create_session_btn)
        main_layout.addLayout(button_layout)


    

    def add_session_card(self, session_id, name, date, tricks_count):
        # Adds one session card to scroll area
        card = QFrame()
        card.setStyleSheet("""
            QFrame {
                border-radius: 10px;
                padding: 10px;               
            }                   
        """)

        card_layout = QHBoxLayout(card)
        card_layout.setSpacing(20)

        name_label = QLabel(name)
        name_label.setStyleSheet("""color: white; font-size: 16px; font-weight: bold;""")
        date_label = QLabel(date)
        date_label.setStyleSheet("""color: white; font-size: 14px;""")
        tricks_label = QLabel(f"Tricks recorded: {tricks_count}")
        tricks_label.setStyleSheet("color: white; font-size: 14px")

        view_btn = QPushButton("View")
        view_btn.setStyleSheet("""
            QPushButton {
                background-color: #8E7BBD;
                color: white;
                border-radius: 6px;
                padding: 5px 10px;                   
            }                       
        """)
        view_btn.setCursor(Qt.PointingHandCursor)
        view_btn.clicked.connect(lambda _, sid=session_id: self.view_session(sid))

        delete_btn = QPushButton("Delete")
        delete_btn.setStyleSheet("""
            QPushButton {
                background-color: #BD554D;
                color: white;
                border-radius: 6px;
                padding: 5px 10px;
            }
        """)
        delete_btn.setCursor(Qt.PointingHandCursor)

        card_layout.addWidget(name_label)
        card_layout.addWidget(date_label)
        card_layout.addWidget(tricks_label)
        card_layout.addStretch()
        card_layout.addWidget(view_btn)
        card_layout.addWidget(delete_btn)


        
        self.sessions_layout.insertWidget(self.sessions_layout.count()-1, card)

    # Display all sessions called from controller
    def display_sessions(self, sessions):
        # Remove old cards
        for i in reversed(range(self.sessions_layout.count())):
            widget = self.sessions_layout.itemAt(i).widget()
            if widget:
                widget.setParent(None)

        # Add new
        for session_id, name, date, tricks_count in sessions:
            display_name = name if name else f"Session #{session_id}"
            self.add_session_card(session_id, display_name, date, tricks_count)
        
        self.subtitle.setText(f"{len(sessions)} Sessions")
    
    def view_session(self, session_id):
        popup = ViewSessionPopup(session_id, parent=self)
        popup.show()


class CreateSessionPopup(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        main_window = self.window() if parent is None else parent.window()
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.Dialog)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setGeometry(main_window.geometry())
        
        self.trick_rows = []  # <-- inicializácia
        self.axis_values = []
        self.rotation_values = []
        self.grab_values = []

        # Overlay
        self.overlay = QFrame(self)
        self.overlay.setStyleSheet("background-color: rgba(0, 0, 0, 220);")
        self.overlay.setGeometry(self.rect())

        # Content
        self.content = QFrame(self)
        self.content.setStyleSheet("""
            QFrame {
                background-color: #2c2c2c;
                border-radius: 20px;
            }
        """)
        self.content.setFixedSize(800, 700)
        self.content.move(
            (self.width() - self.content.width()) // 2,
            (self.height() - self.content.height()) // 2
        )


        # Close button (top-right)
        self.close_btn = QPushButton("✖", self.content)
        self.close_btn.setStyleSheet("""
            QPushButton {
                color: white;
                font-size: 20px;
                background-color: #BD554D;
                border-radius: 10px;
                padding: 2px 6px;
            }
            QPushButton:hover {
                background-color: #FF5555;
            }
        """)
        self.close_btn.setCursor(Qt.PointingHandCursor)
        self.close_btn.setFixedSize(30, 30)
        self.close_btn.move(self.content.width() - self.close_btn.width() - 10, 10)
        self.close_btn.clicked.connect(self.close)

        # Main layout
        main_layout = QVBoxLayout(self.content)
        main_layout.setAlignment(Qt.AlignTop)
        main_layout.setSpacing(15)
        main_layout.setContentsMargins(20, 20, 20, 20)

        # Title
        title = QLabel("Create Session")
        title.setStyleSheet("color: white; font-size: 28px; font-weight: bold;")
        main_layout.addWidget(title, alignment=Qt.AlignCenter)

        # Session name
        name_label = QLabel("Session Name:")
        name_label.setStyleSheet("color: white; font-size: 20px;")
        main_layout.addWidget(name_label)
        self.session_name_input = QLineEdit()
        self.session_name_input.setStyleSheet("font-size: 18px; padding: 4px;")
        main_layout.addWidget(self.session_name_input)

        # Date
        date_label = QLabel("Date:")
        date_label.setStyleSheet("color: white; font-size: 20px;")
        main_layout.addWidget(date_label)
        self.date_input = QDateEdit()
        self.date_input.setCalendarPopup(True)
        self.date_input.setDate(QDate.currentDate())
        self.date_input.setStyleSheet("font-size: 18px; padding: 4px;")
        main_layout.addWidget(self.date_input)

        # Scroll area for tricks
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setStyleSheet("background-color: transparent; border: none;")
        main_layout.addWidget(scroll_area)

        scroll_content = QWidget()
        self.scroll_layout = QVBoxLayout(scroll_content)
        self.scroll_layout.setSpacing(10)
        self.scroll_layout.setContentsMargins(0, 0, 0, 0)
        scroll_area.setWidget(scroll_content)

        # Add Trick button inside scroll area
        self.add_trick_btn = QPushButton("Add Trick")
        self.add_trick_btn.setStyleSheet("""
            QPushButton {
                background-color: #B183F7;
                color: white;
                font-size: 20px;
                padding: 8px 16px;
                border-radius: 6px;
            }
        """)
        self.add_trick_btn.setCursor(Qt.PointingHandCursor)
        self.add_trick_btn.clicked.connect(self.add_trick_row)
        self.scroll_layout.addWidget(self.add_trick_btn, alignment=Qt.AlignRight)

        # Add first trick row
        self.add_trick_row()

        # Save Session button (fixed below scroll)
        self.save_btn = QPushButton("Save Session")
        self.save_btn.setStyleSheet("""
            QPushButton {
                background-color: #5CB85C;
                color: white;
                font-size: 22px;
                padding: 10px 20px;
                border-radius: 8px;
            }
        """)
        self.save_btn.setCursor(Qt.PointingHandCursor)
        main_layout.addWidget(self.save_btn, alignment=Qt.AlignCenter)


        self.save_btn.clicked.connect(self.save_session)

        # Close popup on overlay click

    def add_trick_row(self):
        row_frame = QFrame()
        row_frame.setFixedHeight(70)  # fixná výška každého riadku
        row_layout = QHBoxLayout(row_frame)
        row_layout.setSpacing(20)
        row_layout.setContentsMargins(0, 0, 0, 0)


        # Axis
        axis_label = QLabel("Axis:")
        axis_label.setStyleSheet("color: white; font-size: 20px;")
        axis_combo = QComboBox()
        axis_combo.addItems(getattr(self, "axis_values", []))
        axis_combo.setFixedWidth(120)
        axis_combo.setFixedHeight(30)  # vyšší combobox
        axis_combo.setStyleSheet("""
            background-color: #141414; 
            color: white; 
            font-size: 18px; 
            border-radius: 6px;
            padding-left: 4px;
        """)
        axis_combo.wheelEvent = lambda event: None  # zablokovanie scrollu
        
        row_layout.addWidget(axis_label)
        row_layout.addWidget(axis_combo)

        row_layout.addSpacing(30)


        # Degrees
        degrees_label = QLabel("Degrees:")
        degrees_label.setStyleSheet("color: white; font-size: 20px;")
        degrees_combo = QComboBox()
        degrees_combo.addItems(getattr(self, "rotation_values", []))
        degrees_combo.setFixedWidth(80)
        degrees_combo.setFixedHeight(30)
        degrees_combo.setStyleSheet("""
            background-color: #141414; 
            color: white; 
            font-size: 18px; 
            border-radius: 6px;
            padding-left: 4px;
        """)
        degrees_combo.wheelEvent = lambda event: None
        row_layout.addWidget(degrees_label)
        row_layout.addWidget(degrees_combo)

        row_layout.addSpacing(30)

        # Grab
        grab_label = QLabel("Grab:")
        grab_label.setStyleSheet("color: white; font-size: 20px;")
        grab_combo = QComboBox()
        grab_combo.addItems(getattr(self, "grab_values", []))
        grab_combo.setFixedWidth(120)
        grab_combo.setFixedHeight(30)
        grab_combo.setStyleSheet("""
            background-color: #141414; 
            color: white; 
            font-size: 18px; 
            border-radius: 6px;
            padding-left: 4px;
        """)
        grab_combo.wheelEvent = lambda event: None
        row_layout.addWidget(grab_label)
        row_layout.addWidget(grab_combo)


        # Remove button
        remove_btn = QPushButton("✖")
        remove_btn.setFixedWidth(30)
        remove_btn.setStyleSheet("""
            QPushButton {
                color: white;
                font-size: 18px;
                background-color: #BD554D;
                border-radius: 6px;
            }
        """)
        remove_btn.setCursor(Qt.PointingHandCursor)
        remove_btn.clicked.connect(lambda _, f=row_frame: self.remove_trick_row(f))
        row_layout.addWidget(remove_btn)

        # Store widgets
        self.trick_rows.append({
            "frame": row_frame,
            "axis_combo": axis_combo,
            "degrees_combo": degrees_combo,
            "grab_combo": grab_combo
        })

        # Insert row above Add Trick button
        self.scroll_layout.insertWidget(self.scroll_layout.count() - 1, row_frame)

    def remove_trick_row(self, row_frame):
        self.scroll_layout.removeWidget(row_frame)
        row_frame.setParent(None)
        self.trick_rows = [r for r in self.trick_rows if r["frame"] != row_frame]


    def close_on_click(self, event):
        pos = event.pos()
        if not self.content.geometry().contains(pos):
            self.close()

    # Update comboboxes from controller
    def update_axis_combobox(self, values: list):
        self.axis_values = values
        for row in self.trick_rows:
            row["axis_combo"].clear()
            row["axis_combo"].addItems(values)

    def update_rotation_combobox(self, values: list):
        self.rotation_values = values
        for row in self.trick_rows:
            row["degrees_combo"].clear()
            row["degrees_combo"].addItems(values)

    def update_grab_combobox(self, values: list):
        self.grab_values = values
        for row in self.trick_rows:
            row["grab_combo"].clear()
            row["grab_combo"].addItems(values)
    
    def get_tricks_data(self):
        """Return list of dicts with axis, rotation, grab for each trick row"""
        tricks = []
        for row in self.trick_rows:
            tricks.append({
                "axis": row["axis_combo"].currentText(),
                "rotation": row["degrees_combo"].currentText(),
                "grab": row["grab_combo"].currentText()
            })
        return tricks


    def save_session(self):

        DB_PATH = os.path.join(os.path.dirname(__file__), "../database/app.db")
        DB_PATH = os.path.abspath(DB_PATH)

        session_name = self.session_name_input.text().strip() or None
        session_date = self.date_input.date().toString("yyyy-MM-dd")
        tricks = self.get_tricks_data()  # zo všetkých riadkov

        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        # 1. Vloženie session
        cursor.execute("""
            INSERT INTO session (name, date, user_id)
            VALUES (?, ?, ?)
        """, (session_name, session_date, 1))  # tu 1 je id používateľa
        session_id = cursor.lastrowid

        # 2. Pre každý trik
        for trick in tricks:
            # Najdi axis_id
            cursor.execute("SELECT id FROM tricks_axis WHERE axis_name=? AND rotation=?", 
                        (trick['axis'], trick['rotation']))
            axis_row = cursor.fetchone()
            if not axis_row:
                cursor.execute("INSERT INTO tricks_axis (axis_name, rotation) VALUES (?, ?)",
                            (trick['axis'], trick['rotation']))
                axis_id = cursor.lastrowid
            else:
                axis_id = axis_row[0]

            # Najdi grab_id
            cursor.execute("SELECT id FROM tricks_grab WHERE grab_name=?", (trick['grab'],))
            grab_row = cursor.fetchone()
            if not grab_row:
                cursor.execute("INSERT INTO tricks_grab (grab_name) VALUES (?)", (trick['grab'],))
                grab_id = cursor.lastrowid
            else:
                grab_id = grab_row[0]

            full_name = f"{trick['axis']}-{trick['rotation']}-{trick['grab']}"

            # Skontroluj, či kombinácia už existuje
            cursor.execute("SELECT id FROM combined_trick WHERE axis_id=? AND grab_id=?", (axis_id, grab_id))
            combined_row = cursor.fetchone()
            if combined_row:
                combined_id = combined_row[0]
            else:
                cursor.execute("INSERT INTO combined_trick (axis_id, grab_id, full_name) VALUES (?, ?, ?)",
                            (axis_id, grab_id, full_name))
                combined_id = cursor.lastrowid

            # 3. Spoj session s trickom
            cursor.execute("INSERT INTO session_trick (session_id, trick_id) VALUES (?, ?)",
                        (session_id, combined_id))

        conn.commit()
        conn.close()

        # Zavri popup
        self.close()
        print(f"Session {session_name or f'Session#{session_id}'} saved with {len(tricks)} tricks.")
        
        # Aktualizuj SessionsView hneď po vložení
        if self.parent():
            display_name = session_name or f"Session#{session_id}"
            self.parent().add_session_card(display_name, session_date, len(tricks))


class ViewSessionPopup(QWidget):
    def __init__(self, session_id, parent=None):
        super().__init__(parent)
        main_window = self.window() if parent is None else parent.window()
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.Dialog)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setGeometry(main_window.geometry())

        # Overlay
        self.overlay = QFrame(self)
        self.overlay.setStyleSheet("background-color: rgba(0, 0, 0, 220);")
        self.overlay.setGeometry(self.rect())

        # Content
        self.content = QFrame(self)
        self.content.setStyleSheet("""
            QFrame {
                background-color: #2c2c2c;
                border-radius: 20px;
            }
        """)
        self.content.setFixedSize(800, 700)
        self.content.move(
            (self.width() - self.content.width()) // 2,
            (self.height() - self.content.height()) // 2
        )

        # Close button
        self.close_btn = QPushButton("✖", self.content)
        self.close_btn.setStyleSheet("""
            QPushButton {
                color: white;
                font-size: 20px;
                background-color: #BD554D;
                border-radius: 10px;
                padding: 2px 6px;
            }
            QPushButton:hover { background-color: #FF5555; }
        """)
        self.close_btn.setCursor(Qt.PointingHandCursor)
        self.close_btn.setFixedSize(30, 30)
        self.close_btn.move(self.content.width() - self.close_btn.width() - 10, 10)
        self.close_btn.clicked.connect(self.close)

        # Layout
        main_layout = QVBoxLayout(self.content)
        main_layout.setAlignment(Qt.AlignTop)
        main_layout.setSpacing(15)
        main_layout.setContentsMargins(20, 20, 20, 20)

        # Title
        title = QLabel("View Session")
        title.setStyleSheet("color: white; font-size: 28px; font-weight: bold;")
        main_layout.addWidget(title, alignment=Qt.AlignCenter)

        # Load session info
        conn = sqlite3.connect(model.DB_PATH)
        cursor = conn.cursor()
        cursor.execute("SELECT name, date FROM session WHERE id = ?", (session_id,))
        session_row = cursor.fetchone()
        session_name, session_date = session_row if session_row else (f"Session #{session_id}", "")

        name_label = QLabel(f"Session Name: {session_name}")
        name_label.setStyleSheet("color: white; font-size: 20px;")
        main_layout.addWidget(name_label)

        date_label = QLabel(f"Date: {session_date}")
        date_label.setStyleSheet("color: white; font-size: 20px;")
        main_layout.addWidget(date_label)

        # Scroll area for tricks
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setStyleSheet("background-color: transparent; border: none;")
        main_layout.addWidget(scroll_area)

        scroll_content = QWidget()
        scroll_layout = QVBoxLayout(scroll_content)
        scroll_layout.setSpacing(10)
        scroll_layout.setContentsMargins(0, 0, 0, 0)
        scroll_area.setWidget(scroll_content)

        cursor.execute("""
            SELECT ta.axis_name, ta.rotation, tg.grab_name
            FROM session_trick st
            JOIN combined_trick ct ON st.trick_id = ct.id
            JOIN tricks_axis ta ON ct.axis_id = ta.id
            JOIN tricks_grab tg ON ct.grab_id = tg.id
            WHERE st.session_id = ?
        """, (session_id,))
        tricks = cursor.fetchall()
        conn.close()

        if tricks:
            for axis, rotation, grab in tricks:
                trick_label = QLabel(f"{axis}-{rotation}-{grab}")
                trick_label.setStyleSheet("color: white; font-size: 18px;")
                scroll_layout.addWidget(trick_label)
        else:
            empty_label = QLabel("No tricks recorded for this session.")
            empty_label.setStyleSheet("color: white; font-size: 18px;")
            scroll_layout.addWidget(empty_label)