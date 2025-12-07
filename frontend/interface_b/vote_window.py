from PyQt6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QGridLayout, 
                             QLabel, QPushButton, QMessageBox, QScrollArea, QFrame, QHBoxLayout)
from PyQt6.QtCore import Qt, QSize
from PyQt6.QtGui import QPixmap, QColor, QFont
from shared.utils.api_client import api_client
import sys

# Styles
HEADER_STYLE = """
    QFrame {
        background-color: #b30000;
        border: none;
    }
    QLabel {
        color: white;
        font-weight: bold;
    }
"""

SUBHEADER_STYLE = """
    QFrame {
        background-color: #fce4ec;
        border-bottom: 3px solid #6a1b9a;
    }
"""

CARD_STYLE = """
    QFrame#CandidateCard {
        background-color: white;
        border: 2px solid #e1bee7;
        border-radius: 10px;
    }
    QLabel#NameLabel {
        color: white;
        padding: 5px;
        border-radius: 5px;
        font-weight: bold;
    }
"""

FOOTER_STYLE = """
    QFrame {
        background-color: #f3e5f5;
        border-top: 1px solid #ce93d8;
    }
"""

class CandidateCard(QFrame):
    def __init__(self, candidate, parent_window):
        super().__init__()
        self.setObjectName("CandidateCard")
        self.setFixedSize(220, 350)
        self.candidate = candidate
        self.parent_window = parent_window
        
        layout = QVBoxLayout(self)
        layout.setSpacing(5)
        layout.setContentsMargins(10, 10, 10, 10)
        
        # Photo Placeholder
        self.photo = QLabel()
        self.photo.setFixedSize(150, 150)
        self.photo.setStyleSheet("background-color: #e0e0e0; border-radius: 75px;")
        self.photo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.photo.setText("Photo")
        
        # Photo Container to center
        photo_cont = QWidget()
        photo_layout = QHBoxLayout(photo_cont)
        photo_layout.addWidget(self.photo)
        layout.addWidget(photo_cont)
        
        # Name
        self.name_lbl = QLabel(candidate.get("ballot_name"))
        self.name_lbl.setObjectName("NameLabel")
        self.name_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.name_lbl.setWordWrap(True)
        # Background color based on party or index logic
        # For now, alternating between purple and red/green like the image?
        # Let's pick a default color
        self.name_lbl.setStyleSheet("background-color: #7b1fa2; color: white; padding: 5px; border-radius: 4px; font-weight: bold;") 
        layout.addWidget(self.name_lbl)
        
        # Party Details
        self.party_lbl = QLabel(candidate.get("party_name") or "Independent")
        self.party_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.party_lbl.setStyleSheet("color: #424242; font-size: 11px;")
        layout.addWidget(self.party_lbl)
        
        layout.addStretch()
        
        # Preference Buttons
        btn_layout = QHBoxLayout()
        self.pref_buttons = {}
        for i in range(1, 4):
            btn = QPushButton(str(i))
            btn.setFixedSize(40, 40)
            btn.setCheckable(True)
            btn.setStyleSheet("""
                QPushButton {
                    border: 1px solid #7b1fa2;
                    border-radius: 4px;
                    color: #7b1fa2;
                    background-color: white;
                    font-weight: bold;
                }
                QPushButton:checked {
                    background-color: #7b1fa2;
                    color: white;
                }
            """)
            btn.clicked.connect(lambda _, r=i: self.parent_window.select_preference(r, self))
            btn_layout.addWidget(btn)
            self.pref_buttons[i] = btn
            
        layout.addLayout(btn_layout)

    def update_state(self, current_prefs):
        # Update button states based on global preferences
        cand_id = self.candidate["id"]
        for rank, btn in self.pref_buttons.items():
            # If this rank is assigned to THIS candidate
            if current_prefs[rank] == cand_id:
                btn.setChecked(True)
                # Change color per rank if desired? 
                # Image implies Purple background for all selected?
            else:
                btn.setChecked(False)
                # Optimization: Disable if rank is taken by someone else?
                # User flow: Clicking a rank button should override previous selection for that rank.

class VoteWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Election Commission - Voting Interface")
        self.resize(1024, 768)
        self.setStyleSheet(HEADER_STYLE + SUBHEADER_STYLE + CARD_STYLE + FOOTER_STYLE)
        
        self.preferences = {1: None, 2: None, 3: None}
        self.candidates = []
        
        # Main Layout
        central = QWidget()
        central.setStyleSheet("background-color: #f3e5f5;")
        self.setCentralWidget(central)
        main_layout = QVBoxLayout(central)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # 1. Header (Red)
        header = QFrame()
        header.setFixedHeight(60)
        header.setStyleSheet("background-color: #b71c1c;")
        header_layout = QHBoxLayout(header)
        title = QLabel("PRESIDENTIAL ELECTION - 2030") # Sinhala text mock
        title.setStyleSheet("color: white; font-size: 18px; font-weight: bold;")
        header_layout.addWidget(title)
        header_layout.addStretch()
        main_layout.addWidget(header)
        
        # 2. Subheader (Election Commission info)
        subheader = QFrame()
        subheader.setFixedHeight(80)
        subheader.setStyleSheet("background-color: #f8bbd0; border-bottom: 4px solid #7b1fa2;") # Pinkish bg
        sub_layout = QVBoxLayout(subheader)
        sub_lbl = QLabel("Election Commission")
        sub_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        sub_lbl.setStyleSheet("color: #333; font-weight: bold; font-size: 14px;")
        sub_layout.addWidget(sub_lbl)
        main_layout.addWidget(subheader)
        
        # 3. Grid Area
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("background-color: #f3e5f5; border: none;")
        self.grid_widget = QWidget()
        self.grid_widget.setStyleSheet("background-color: #f3e5f5;")
        self.grid_layout = QGridLayout(self.grid_widget)
        self.grid_layout.setSpacing(20)
        self.grid_layout.setContentsMargins(40, 20, 40, 20)
        scroll.setWidget(self.grid_widget)
        main_layout.addWidget(scroll)
        
        # 4. Footer (Preferences & Actions)
        footer = QFrame()
        footer.setFixedHeight(150)
        footer.setStyleSheet("background-color: #fce4ec; border-top: 2px solid #ce93d8;")
        footer_layout = QHBoxLayout(footer)
        footer_layout.setContentsMargins(20, 10, 20, 10)
        
        # Left: Thumbnails
        items_layout = QHBoxLayout()
        self.pref_thumbnails = {}
        for i in range(1, 4):
            cont = QWidget()
            vbox = QVBoxLayout(cont)
            vbox.setSpacing(2)
            # Rank Number
            rk = QLabel(str(i))
            rk.setStyleSheet("color: #880e4f; font-weight: bold; font-size: 16px;")
            rk.setAlignment(Qt.AlignmentFlag.AlignCenter)
            vbox.addWidget(rk)
            
            # Thumbnail Frame
            thumb = QLabel()
            thumb.setFixedSize(60, 60)
            thumb.setStyleSheet("background-color: #e0e0e0; border: 1px solid #999; border-radius: 5px;")
            thumb.setAlignment(Qt.AlignmentFlag.AlignCenter)
            vbox.addWidget(thumb)
            
            # Name
            nm = QLabel("None")
            nm.setFixedWidth(80)
            nm.setAlignment(Qt.AlignmentFlag.AlignCenter)
            nm.setStyleSheet("font-size: 10px; color: #333;")
            vbox.addWidget(nm)
            
            items_layout.addWidget(cont)
            self.pref_thumbnails[i] = (thumb, nm)
            
        footer_layout.addLayout(items_layout)
        footer_layout.addStretch()
        
        # Right: Buttons
        btn_box = QHBoxLayout()
        
        reset_btn = QPushButton("Reset\nRestart")
        reset_btn.setFixedSize(120, 50)
        reset_btn.setStyleSheet("""
            QPushButton {
                background-color: #fdd835; 
                color: black; 
                font-weight: bold; 
                border-radius: 5px;
                border: 1px solid #fbc02d;
            }
            QPushButton:hover { background-color: #fff176; }
        """)
        reset_btn.clicked.connect(self.reset_preferences)
        btn_box.addWidget(reset_btn)
        
        confirm_btn = QPushButton("Confirm Vote")
        confirm_btn.setFixedSize(150, 50)
        confirm_btn.setStyleSheet("""
            QPushButton {
                background-color: #00c853; 
                color: white; 
                font-weight: bold; 
                font-size: 14px;
                border-radius: 5px;
                border: 1px solid #00a040;
            }
            QPushButton:hover { background-color: #69f0ae; }
        """)
        confirm_btn.clicked.connect(self.submit_vote)
        btn_box.addWidget(confirm_btn)
        
        footer_layout.addLayout(btn_box)
        main_layout.addWidget(footer)
        
        self.card_widgets = []
        self.load_candidates()

    def load_candidates(self):
        try:
            response = api_client.get("/interface_b/candidates")
            if response.status_code == 200:
                self.candidates = response.json()
                self.populate_grid()
            else:
                QMessageBox.critical(self, "Error", "Failed to load candidates")
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))

    def populate_grid(self):
        # Clear grid
        for i in reversed(range(self.grid_layout.count())): 
            self.grid_layout.itemAt(i).widget().setParent(None)
        self.card_widgets = []
        
        row, col = 0, 0
        cols = 4  # Image shows 4 columns
        
        for cand in self.candidates:
            card = CandidateCard(cand, self)
            self.grid_layout.addWidget(card, row, col)
            self.card_widgets.append(card)
            col += 1
            if col >= cols:
                col = 0
                row += 1

    def select_preference(self, rank, card_widget):
        cand_id = card_widget.candidate["id"]
        
        # Logic: 
        # 1. If this candidate is already selected for THIS rank -> deselect it? 
        #    (Or just keep it confirmed. Toggle behavior is user friendly).
        if self.preferences[rank] == cand_id:
            self.preferences[rank] = None
        else:
            # 2. If this candidate is selected for ANOTHER rank -> remove from that rank
            for r, cid in list(self.preferences.items()):
                if cid == cand_id:
                    self.preferences[r] = None
            
            # 3. If another candidate has THIS rank -> unassign that candidate
            # (handled by straight assignment, but we need to update UI)
            
            self.preferences[rank] = cand_id
            
        self.refresh_ui()

    def reset_preferences(self):
        self.preferences = {1: None, 2: None, 3: None}
        self.refresh_ui()

    def refresh_ui(self):
        # Update all cards
        for card in self.card_widgets:
            card.update_state(self.preferences)
            
        # Update Footer Thumbnails
        for r in range(1, 4):
            thumb_lbl, name_lbl = self.pref_thumbnails[r]
            cid = self.preferences[r]
            cand = next((c for c in self.candidates if c["id"] == cid), None)
            
            if cand:
                name_lbl.setText(cand.get("ballot_name"))
                thumb_lbl.setText("IMG") # In real app, set pixmap
                thumb_lbl.setStyleSheet("background-color: #ba68c8; color: white;")
            else:
                name_lbl.setText("None")
                thumb_lbl.setText("")
                thumb_lbl.setStyleSheet("background-color: #e0e0e0;")

    def submit_vote(self):
        # Basic validation
        filtered_prefs = {str(k): v for k, v in self.preferences.items() if v}
        if not filtered_prefs:
            QMessageBox.warning(self, "Warning", "Select at least one preference")
            return
            
        # Confirm Dialog
        reply = QMessageBox.question(self, 'Confirm', 
                                     "Are you sure you want to cast your vote?\nThis action cannot be undone.",
                                     QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No, 
                                     QMessageBox.StandardButton.No)

        if reply == QMessageBox.StandardButton.Yes:
            # Prepare payload
            payload = {"preferences": {int(k): v for k, v in filtered_prefs.items()}}
            
            try:
                response = api_client.post("/interface_b/vote", payload)
                if response.status_code == 201:
                    QMessageBox.information(self, "Success", "Vote Submitted Successfully!")
                    self.reset_preferences()
                else:
                    QMessageBox.critical(self, "Error", f"Failed: {response.text}")
            except Exception as e:
                QMessageBox.critical(self, "Error", str(e))
