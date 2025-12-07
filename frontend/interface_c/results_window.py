from PyQt6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QTextEdit, 
                             QPushButton, QMessageBox)
from shared.utils.api_client import api_client
import json

class ResultsWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Results Dashboard (Interface C)")
        self.resize(600, 600)
        
        central = QWidget()
        self.setCentralWidget(central)
        layout = QVBoxLayout(central)
        
        self.text_area = QTextEdit()
        self.text_area.setReadOnly(True)
        layout.addWidget(self.text_area)
        
        self.refresh_btn = QPushButton("Refresh Results")
        self.refresh_btn.clicked.connect(self.load_results)
        layout.addWidget(self.refresh_btn)
        
        self.load_results()

    def load_results(self):
        try:
            response = api_client.get("/interface_c/results")
            if response.status_code == 200:
                data = response.json()
                self.display_results(data)
            else:
                self.text_area.setText(f"Error loading results: {response.text}")
        except Exception as e:
            self.text_area.setText(f"Connection Error: {e}")

    def display_results(self, data):
        text = "ELECTION RESULTS (Decrypted)\n"
        text += "=" * 40 + "\n\n"
        
        # data is {candidate_id: {1: count, 2: count, 3: count}}
        # We need to fetch candidate names ideally, but for now showing IDs and Counts
        # (In a real app, client would pre-fetch candidates to map IDs or backend sends names)
        
        for cand_id, counts in data.items():
            text += f"Candidate ID: {cand_id}\n"
            text += f"  Rank 1 Votes: {counts.get('1', 0)}\n"
            text += f"  Rank 2 Votes: {counts.get('2', 0)}\n"
            text += f"  Rank 3 Votes: {counts.get('3', 0)}\n"
            text += "-" * 20 + "\n"
            
        self.text_area.setText(text)
