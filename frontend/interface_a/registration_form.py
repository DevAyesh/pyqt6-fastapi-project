from PyQt6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QFormLayout, 
                             QLineEdit, QComboBox, QDateEdit, QPushButton, 
                             QMessageBox, QCheckBox, QLabel, QScrollArea)
from PyQt6.QtCore import QDate
from shared.utils.api_client import api_client
from shared.schemas.candidate_schema import Gender, NominationType

class RegistrationForm(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Candidate Registration (Interface A)")
        self.resize(600, 800)

        # Main Widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)

        # Scroll Area
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        content_widget = QWidget()
        self.form_layout = QFormLayout(content_widget)
        scroll.setWidget(content_widget)
        main_layout.addWidget(scroll)

        # --- Fields ---
        self.full_name = QLineEdit()
        self.form_layout.addRow("Full Name:", self.full_name)

        self.ballot_name = QLineEdit()
        self.form_layout.addRow("Ballot Name:", self.ballot_name)

        self.dob = QDateEdit()
        self.dob.setDisplayFormat("yyyy-MM-dd")
        self.dob.setCalendarPopup(True)
        self.form_layout.addRow("Date of Birth:", self.dob)

        self.nic = QLineEdit()
        self.form_layout.addRow("NIC:", self.nic)

        self.gender = QComboBox()
        self.gender.addItems([g.value for g in Gender])
        self.form_layout.addRow("Gender:", self.gender)

        self.address = QLineEdit()
        self.form_layout.addRow("Address:", self.address)
        
        self.contact = QLineEdit()
        self.form_layout.addRow("Contact Number:", self.contact)

        self.email = QLineEdit()
        self.form_layout.addRow("Email:", self.email)

        # Electoral Info
        self.is_registered = QCheckBox("Is Registered Voter")
        self.form_layout.addRow(self.is_registered)

        self.electoral_district = QLineEdit()
        self.form_layout.addRow("Electoral District:", self.electoral_district)
        
        self.nomination_type = QComboBox()
        self.nomination_type.addItems([n.value for n in NominationType])
        self.nomination_type.currentTextChanged.connect(self.toggle_party_fields)
        self.form_layout.addRow("Nomination Type:", self.nomination_type)

        # Party Fields
        self.party_name = QLineEdit()
        self.party_label = QLabel("Party Name:")
        self.form_layout.addRow(self.party_label, self.party_name)

        # Submit
        self.submit_btn = QPushButton("Register Candidate")
        self.submit_btn.clicked.connect(self.submit_form)
        main_layout.addWidget(self.submit_btn)

        self.toggle_party_fields(self.nomination_type.currentText())

    def toggle_party_fields(self, text):
        visible = (text == NominationType.PARTY.value)
        self.party_name.setVisible(visible)
        self.party_label.setVisible(visible)

    def submit_form(self):
        data = {
            "full_name": self.full_name.text(),
            "ballot_name": self.ballot_name.text(),
            "date_of_birth": self.dob.date().toString("yyyy-MM-dd"),
            "nic": self.nic.text(),
            "gender": self.gender.currentText(),
            "address": self.address.text(),
            "contact_number": self.contact.text(),
            "email": self.email.text(),
            "is_registered_voter": self.is_registered.isChecked(),
            "electoral_district": self.electoral_district.text(),
            "nomination_type": self.nomination_type.currentText(),
            "party_name": self.party_name.text() if self.nomination_type.currentText() == "PARTY" else None
        }

        try:
            response = api_client.post("/interface_a/candidates", data)
            if response.status_code == 201:
                QMessageBox.information(self, "Success", "Candidate Registered Successfully!")
                self.close()
            else:
                QMessageBox.critical(self, "Error", f"Failed: {response.text}")
        except Exception as e:
            QMessageBox.critical(self, "Error", str(e))
