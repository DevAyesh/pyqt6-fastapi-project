from PyQt6.QtWidgets import QWidget, QVBoxLayout, QFormLayout, QHBoxLayout, QMessageBox, QLabel, QScrollArea, QFrame
from PyQt6.QtCore import QDate, Qt
from PyQt6.QtGui import QFont
from qfluentwidgets import (
    CardWidget, LineEdit, ComboBox, DateEdit, 
    PushButton, CheckBox, TextEdit, PrimaryPushButton,
    setTheme, Theme, isDarkTheme
)
from shared.utils.api_client import api_client
from shared.schemas.candidate_schema import Gender, NominationType

class RegistrationForm(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Presidential Candidate Registration")
        self.resize(950, 850)
        
        # Set Fluent Design theme to light mode for white background
        setTheme(Theme.LIGHT)
        
        # Apply comprehensive QSS for modern appearance
        self.setStyleSheet("""
            /* Main Widget */
            QWidget {
                background-color: #f5f7fa;
                font-family: 'Segoe UI', Arial, sans-serif;
            }
            
            /* Card Widgets */
            CardWidget {
                background-color: white;
                border-radius: 12px;
                border: 1px solid #e5e7eb;
            }
            
            /* Line Edits */
            LineEdit {
                background-color: white;
                border: 2px solid #e0e0e0;
                border-radius: 8px;
                padding: 10px 14px;
                font-size: 14px;
                color: #1f2937;
            }
            
            LineEdit:hover {
                border-color: #3b82f6;
                background-color: #f8fafc;
            }
            
            LineEdit:focus {
                border-color: #2563eb;
                background-color: #eff6ff;
            }
            
            /* ComboBox */
            ComboBox {
                background-color: white;
                border: 2px solid #e0e0e0;
                border-radius: 8px;
                padding: 10px 14px;
                font-size: 14px;
                color: #1f2937;
            }
            
            ComboBox:hover {
                border-color: #3b82f6;
                background-color: #f8fafc;
            }
            
            ComboBox:focus {
                border-color: #2563eb;
                background-color: #eff6ff;
            }
            
            ComboBox QAbstractItemView {
                background-color: white;
                border: 2px solid #3b82f6;
                border-radius: 8px;
                selection-background-color: #3b82f6;
                selection-color: white;
                padding: 4px;
            }
            
            ComboBox QAbstractItemView::item {
                min-height: 32px;
                padding: 4px 8px;
                border-radius: 4px;
            }
            
            ComboBox QAbstractItemView::item:hover {
                background-color: #eff6ff;
                color: #1f2937;
            }
            
            /* DateEdit */
            DateEdit {
                background-color: white;
                border: 2px solid #e0e0e0;
                border-radius: 8px;
                padding: 10px 14px;
                font-size: 14px;
                color: #1f2937;
            }
            
            DateEdit:hover {
                border-color: #3b82f6;
                background-color: #f8fafc;
            }
            
            DateEdit:focus {
                border-color: #2563eb;
                background-color: #eff6ff;
            }
            
            /* Calendar Widget Styling */
            QCalendarWidget {
                background-color: white;
                border-radius: 12px;
                border: 2px solid #3b82f6;
            }
            
            QCalendarWidget QToolButton {
                background-color: transparent;
                color: #1f2937;
                font-size: 14px;
                font-weight: 600;
                padding: 6px;
                border-radius: 6px;
            }
            
            QCalendarWidget QToolButton:hover {
                background-color: #eff6ff;
            }
            
            QCalendarWidget QMenu {
                background-color: white;
                border: 1px solid #e5e7eb;
                border-radius: 8px;
            }
            
            QCalendarWidget QSpinBox {
                background-color: white;
                border: 2px solid #e0e0e0;
                border-radius: 6px;
                padding: 4px;
                font-size: 14px;
            }
            
            QCalendarWidget QWidget#qt_calendar_navigationbar {
                background-color: #3b82f6;
                border-top-left-radius: 12px;
                border-top-right-radius: 12px;
            }
            
            QCalendarWidget QWidget#qt_calendar_navigationbar QToolButton {
                color: white;
            }
            
            QCalendarWidget QAbstractItemView {
                selection-background-color: #3b82f6;
                selection-color: white;
                border-radius: 8px;
            }
            
            /* TextEdit */
            TextEdit {
                background-color: white;
                border: 2px solid #e0e0e0;
                border-radius: 8px;
                padding: 10px 14px;
                font-size: 14px;
                color: #1f2937;
            }
            
            TextEdit:hover {
                border-color: #3b82f6;
                background-color: #f8fafc;
            }
            
            TextEdit:focus {
                border-color: #2563eb;
                background-color: #eff6ff;
            }
            
            /* CheckBox */
            CheckBox {
                font-size: 14px;
                color: #1f2937;
                spacing: 8px;
            }
            
            CheckBox::indicator {
                width: 20px;
                height: 20px;
                border-radius: 6px;
                border: 2px solid #d1d5db;
                background-color: white;
            }
            
            CheckBox::indicator:hover {
                border-color: #3b82f6;
                background-color: #f8fafc;
            }
            
            CheckBox::indicator:checked {
                background-color: #3b82f6;
                border-color: #3b82f6;
            }
            
            /* PushButton */
            PushButton {
                background-color: white;
                border: 2px solid #d1d5db;
                border-radius: 8px;
                padding: 12px 28px;
                font-size: 14px;
                font-weight: 600;
                color: #374151;
            }
            
            PushButton:hover {
                background-color: #f3f4f6;
                border-color: #9ca3af;
            }
            
            PushButton:pressed {
                background-color: #e5e7eb;
            }
            
            /* PrimaryPushButton */
            PrimaryPushButton {
                background-color: #2563eb;
                border: 2px solid #2563eb;
                border-radius: 8px;
                padding: 12px 28px;
                font-size: 14px;
                font-weight: 600;
                color: white;
            }
            
            PrimaryPushButton:hover {
                background-color: #1d4ed8;
                border-color: #1d4ed8;
            }
            
            PrimaryPushButton:pressed {
                background-color: #1e40af;
                border-color: #1e40af;
            }
            
            /* Labels */
            QLabel {
                color: #374151;
                font-size: 14px;
                background-color: transparent;
            }
            
            /* Scroll Area */
            QScrollArea {
                border: none;
                background-color: #f5f7fa;
            }
            
            QScrollBar:vertical {
                background-color: #f5f7fa;
                width: 12px;
                border-radius: 6px;
            }
            
            QScrollBar::handle:vertical {
                background-color: #cbd5e1;
                border-radius: 6px;
                min-height: 30px;
            }
            
            QScrollBar::handle:vertical:hover {
                background-color: #94a3b8;
            }
            
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0px;
            }
            
            QScrollBar:horizontal {
                background-color: #f5f7fa;
                height: 12px;
                border-radius: 6px;
            }
            
            QScrollBar::handle:horizontal {
                background-color: #cbd5e1;
                border-radius: 6px;
                min-width: 30px;
            }
            
            QScrollBar::handle:horizontal:hover {
                background-color: #94a3b8;
            }
            
            QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {
                width: 0px;
            }
        """)
        
        # Main Widget Layout
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Header
        header = self.create_header()
        main_layout.addWidget(header)

        # Scroll Area
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        
        content_widget = QWidget()
        content_layout = QVBoxLayout(content_widget)
        content_layout.setContentsMargins(40, 30, 40, 30)
        content_layout.setSpacing(20)

        # Personal Details Section
        personal_card = self.create_personal_details_section()
        content_layout.addWidget(personal_card)

        # Contact Details Section
        contact_card = self.create_contact_details_section()
        content_layout.addWidget(contact_card)

        # Electoral Qualification Section
        electoral_card = self.create_electoral_qualification_section()
        content_layout.addWidget(electoral_card)

        # Nomination Details Section
        nomination_card = self.create_nomination_section()
        content_layout.addWidget(nomination_card)

        content_widget.setLayout(content_layout)
        scroll.setWidget(content_widget)
        main_layout.addWidget(scroll)

        # Submit Buttons
        button_container = self.create_button_container()
        main_layout.addWidget(button_container)

    def create_header(self):
        """Create the professional header section"""
        header = QWidget()
        header.setStyleSheet("""
            QWidget {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #1e40af, stop:1 #2563eb);
            }
        """)
        header.setFixedHeight(80)
        
        header_layout = QVBoxLayout(header)
        header_layout.setContentsMargins(40, 20, 40, 20)
        
        title = QLabel("Presidential Candidate Registration")
        title.setStyleSheet("""
            color: white; 
            font-size: 22px; 
            font-weight: 700;
            letter-spacing: 0.5px;
            background-color: transparent;
        """)
        title.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
        
        subtitle = QLabel("Official Nomination Form")
        subtitle.setStyleSheet("""
            color: rgba(255, 255, 255, 0.85);
            font-size: 13px;
            font-weight: 400;
            margin-top: 2px;
            background-color: transparent;
        """)
        subtitle.setAlignment(Qt.AlignmentFlag.AlignLeft)
        
        header_layout.addWidget(title)
        header_layout.addWidget(subtitle)
        return header

    def create_personal_details_section(self):
        """Create Personal Details section with Fluent Design"""
        card = CardWidget()
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(0, 0, 0, 0)
        card_layout.setSpacing(0)
        
        # Title
        title = QLabel("📋 Personal Details")
        title.setStyleSheet("font-size: 15px; font-weight: 600; color: #111827; padding: 20px 25px 15px 25px; background-color: transparent;")
        card_layout.addWidget(title)
        
        # Form layout container
        form_container = QWidget()
        form_container.setStyleSheet("background-color: transparent;")
        layout = QFormLayout(form_container)
        layout.setSpacing(18)
        layout.setContentsMargins(25, 10, 25, 25)
        layout.setLabelAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)

        # Full name
        self.full_name = LineEdit()
        self.full_name.setPlaceholderText("Enter full legal name as per NIC")
        layout.addRow(self.create_label("Full name:", True), self.full_name)

        # Ballot name
        self.ballot_name = LineEdit()
        self.ballot_name.setPlaceholderText("Name as it will appear on ballot")
        layout.addRow(self.create_label("Ballot name:", True), self.ballot_name)

        # Date of birth
        self.dob = DateEdit()
        self.dob.setCalendarPopup(True)
        self.dob.setDate(QDate.currentDate().addYears(-30))
        dob_container = self.create_field_with_helper(
            self.dob, 
            "Must be at least 30 years old"
        )
        layout.addRow(self.create_label("Date of birth:", True), dob_container)

        # NIC
        self.nic = LineEdit()
        self.nic.setPlaceholderText("10 or 12 digit NIC number")
        self.nic.setMaxLength(12)
        layout.addRow(self.create_label("NIC:", True), self.nic)

        # Gender
        self.gender = ComboBox()
        self.gender.addItems(["Select gender", "MALE", "FEMALE", "OTHER"])
        layout.addRow(self.create_label("Gender:", True), self.gender)
        
        card_layout.addWidget(form_container)

        return card

    def create_contact_details_section(self):
        """Create Contact Details section with Fluent Design"""
        card = CardWidget()
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(0, 0, 0, 0)
        card_layout.setSpacing(0)
        
        # Title
        title = QLabel("📞 Contact Details")
        title.setStyleSheet("font-size: 15px; font-weight: 600; color: #111827; padding: 20px 25px 15px 25px; background-color: transparent;")
        card_layout.addWidget(title)
        
        # Form layout container
        form_container = QWidget()
        form_container.setStyleSheet("background-color: transparent;")
        layout = QFormLayout(form_container)
        layout.setSpacing(18)
        layout.setContentsMargins(25, 10, 25, 25)
        layout.setLabelAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)

        # Permanent Residence Address
        self.address = TextEdit()
        self.address.setPlaceholderText("Full permanent address with postal code")
        self.address.setMaximumHeight(70)
        address_container = self.create_field_with_helper(
            self.address,
            "Must match address in Electoral Register"
        )
        layout.addRow(self.create_label("Permanent address:", True), address_container)

        # Current / Mailing Address
        self.mailing_address = TextEdit()
        self.mailing_address.setPlaceholderText("Leave empty if same as permanent address")
        self.mailing_address.setMaximumHeight(70)
        mailing_container = self.create_field_with_helper(
            self.mailing_address,
            "Only if different from permanent address"
        )
        layout.addRow(self.create_label("Mailing address:"), mailing_container)

        # Contact number
        self.contact = LineEdit()
        self.contact.setPlaceholderText("+94 XX XXX XXXX")
        layout.addRow(self.create_label("Contact number:", True), self.contact)

        # Email
        self.email = LineEdit()
        self.email.setPlaceholderText("candidate@example.com")
        layout.addRow(self.create_label("Email address:", True), self.email)
        
        card_layout.addWidget(form_container)
        return card

    def create_electoral_qualification_section(self):
        """Create Electoral Qualification section with Fluent Design"""
        card = CardWidget()
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(0, 0, 0, 0)
        card_layout.setSpacing(0)
        
        # Title
        title = QLabel("🗳️ Electoral Qualification")
        title.setStyleSheet("font-size: 15px; font-weight: 600; color: #111827; padding: 20px 25px 15px 25px; background-color: transparent;")
        card_layout.addWidget(title)
        
        # Content container
        content_container = QWidget()
        content_container.setStyleSheet("background-color: transparent;")
        layout = QVBoxLayout(content_container)
        layout.setSpacing(18)
        layout.setContentsMargins(25, 10, 25, 25)

        # Registered voter checkbox
        checkbox_container = QWidget()
        checkbox_container.setStyleSheet("""
            QWidget {
                background-color: rgba(59, 130, 246, 0.1);
                border: 1.5px solid rgba(59, 130, 246, 0.3);
                border-radius: 8px;
                padding: 14px;
            }
        """)
        checkbox_layout = QHBoxLayout(checkbox_container)
        checkbox_layout.setContentsMargins(6, 0, 6, 0)
        
        self.is_registered = CheckBox("Candidate is a registered voter in the National Voter Registry")
        checkbox_layout.addWidget(self.is_registered)
        
        layout.addWidget(checkbox_container)

        # Divider
        divider = QFrame()
        divider.setFrameShape(QFrame.Shape.HLine)
        divider.setStyleSheet("background-color: rgba(0, 0, 0, 0.1); max-height: 1px;")
        layout.addWidget(divider)

        # Form for electoral details
        form_layout = QFormLayout()
        form_layout.setSpacing(18)
        form_layout.setLabelAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)

        self.electoral_district = LineEdit()
        self.electoral_district.setPlaceholderText("e.g., Colombo")
        form_layout.addRow(self.create_label("Electoral District:"), self.electoral_district)

        self.polling_division = LineEdit()
        self.polling_division.setPlaceholderText("e.g., Colombo Central")
        form_layout.addRow(self.create_label("Polling Division:"), self.polling_division)

        self.gn_division = LineEdit()
        self.gn_division.setPlaceholderText("Gram Niladhari Division")
        form_layout.addRow(self.create_label("GN Division:"), self.gn_division)

        self.registration_number = LineEdit()
        self.registration_number.setPlaceholderText("Voter registration number")
        form_layout.addRow(self.create_label("Registration No:"), self.registration_number)

        layout.addLayout(form_layout)
        card_layout.addWidget(content_container)
        return card

    def create_nomination_section(self):
        """Create Nomination Details section with Fluent Design"""
        card = CardWidget()
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(0, 0, 0, 0)
        card_layout.setSpacing(0)
        
        # Title
        title = QLabel("🎯 Nomination Details")
        title.setStyleSheet("font-size: 15px; font-weight: 600; color: #111827; padding: 20px 25px 15px 25px; background-color: transparent;")
        card_layout.addWidget(title)
        
        # Form layout container
        form_container = QWidget()
        form_container.setStyleSheet("background-color: transparent;")
        layout = QFormLayout(form_container)
        layout.setSpacing(18)
        layout.setContentsMargins(25, 10, 25, 25)
        layout.setLabelAlignment(Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter)

        # Nomination Type
        self.nomination_type = ComboBox()
        self.nomination_type.addItems([n.value for n in NominationType])
        self.nomination_type.currentTextChanged.connect(self.toggle_party_fields)
        layout.addRow(self.create_label("Nomination Type:", True), self.nomination_type)

        # Party Fields
        self.party_name = LineEdit()
        self.party_name.setPlaceholderText("Political party name")
        self.party_label = self.create_label("Party Name:")
        layout.addRow(self.party_label, self.party_name)

        self.party_secretary = LineEdit()
        self.party_secretary.setPlaceholderText("Full name of party secretary")
        self.party_secretary_label = self.create_label("Party Secretary:")
        layout.addRow(self.party_secretary_label, self.party_secretary)

        # Independent Fields
        self.nominator_nic = LineEdit()
        self.nominator_nic.setPlaceholderText("NIC of nominator")
        self.nominator_nic.setMaxLength(12)
        self.nominator_nic_label = self.create_label("Nominator NIC:")
        layout.addRow(self.nominator_nic_label, self.nominator_nic)
        
        card_layout.addWidget(form_container)
        self.toggle_party_fields(self.nomination_type.currentText())
        return card

    def create_button_container(self):
        """Create professional button container with Fluent Design buttons"""
        container = QWidget()
        container.setStyleSheet("""
            QWidget {
                background-color: transparent;
                border-top: 1px solid rgba(0, 0, 0, 0.1);
            }
        """)
        container.setFixedHeight(80)
        
        button_layout = QHBoxLayout(container)
        button_layout.setContentsMargins(40, 20, 40, 20)
        button_layout.setSpacing(12)
        
        button_layout.addStretch()
        
        # Reset button
        reset_btn = PushButton("Reset Form")
        reset_btn.clicked.connect(self.reset_form)
        button_layout.addWidget(reset_btn)
        
        # Submit button (Primary)
        submit_btn = PrimaryPushButton("Register Candidate")
        submit_btn.clicked.connect(self.submit_form)
        button_layout.addWidget(submit_btn)
        
        return container

    def create_label(self, text, required=False):
        """Create a form label with optional required indicator"""
        if required:
            label = QLabel(f"{text} <span style='color: #dc2626;'>*</span>")
        else:
            label = QLabel(text)
        label.setStyleSheet("font-size: 13px; color: #374151; font-weight: 500;")
        return label

    def create_field_with_helper(self, widget, helper_text):
        """Create a widget with helper text below"""
        container = QWidget()
        container_layout = QVBoxLayout(container)
        container_layout.setContentsMargins(0, 0, 0, 0)
        container_layout.setSpacing(6)
        
        container_layout.addWidget(widget)
        
        helper_label = QLabel(helper_text)
        helper_label.setStyleSheet("""
            color: #6b7280;
            font-size: 12px;
            font-style: italic;
            font-weight: 400;
        """)
        container_layout.addWidget(helper_label)
        
        return container

    def toggle_party_fields(self, text):
        """Toggle party/independent fields based on nomination type"""
        is_party = (text == NominationType.PARTY.value)
        
        self.party_name.setVisible(is_party)
        self.party_label.setVisible(is_party)
        self.party_secretary.setVisible(is_party)
        self.party_secretary_label.setVisible(is_party)
        
        self.nominator_nic.setVisible(not is_party)
        self.nominator_nic_label.setVisible(not is_party)

    def reset_form(self):
        """Reset all form fields with confirmation"""
        reply = QMessageBox.question(
            self,
            "Confirm Reset",
            "Are you sure you want to clear all fields?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            self.full_name.clear()
            self.ballot_name.clear()
            self.dob.setDate(QDate.currentDate().addYears(-30))
            self.nic.clear()
            self.gender.setCurrentIndex(0)
            self.address.clear()
            self.mailing_address.clear()
            self.contact.clear()
            self.email.clear()
            self.is_registered.setChecked(False)
            self.electoral_district.clear()
            self.polling_division.clear()
            self.gn_division.clear()
            self.registration_number.clear()
            self.nomination_type.setCurrentIndex(0)
            self.party_name.clear()
            self.party_secretary.clear()
            self.nominator_nic.clear()

    def submit_form(self):
        """Submit the registration form with validation"""
        # Get gender value
        gender_text = self.gender.currentText()
        if gender_text == "Select gender":
            QMessageBox.warning(self, "Validation Error", "Please select a gender.")
            self.gender.setFocus()
            return
        
        # Basic validation
        if not self.full_name.text().strip():
            QMessageBox.warning(self, "Validation Error", "Please enter the full name.")
            self.full_name.setFocus()
            return
        
        if not self.ballot_name.text().strip():
            QMessageBox.warning(self, "Validation Error", "Please enter the ballot name.")
            self.ballot_name.setFocus()
            return
        
        if not self.nic.text().strip():
            QMessageBox.warning(self, "Validation Error", "Please enter the NIC number.")
            self.nic.setFocus()
            return
        
        if not self.address.toPlainText().strip():
            QMessageBox.warning(self, "Validation Error", "Please enter the permanent address.")
            self.address.setFocus()
            return
        
        if not self.contact.text().strip():
            QMessageBox.warning(self, "Validation Error", "Please enter the contact number.")
            self.contact.setFocus()
            return
        
        if not self.email.text().strip():
            QMessageBox.warning(self, "Validation Error", "Please enter the email address.")
            self.email.setFocus()
            return

        data = {
            "full_name": self.full_name.text().strip(),
            "ballot_name": self.ballot_name.text().strip(),
            "date_of_birth": self.dob.date.toString("yyyy-MM-dd"),
            "nic": self.nic.text().strip(),
            "gender": gender_text,
            "address": self.address.toPlainText().strip(),
            "contact_number": self.contact.text().strip(),
            "email": self.email.text().strip(),
            "is_registered_voter": self.is_registered.isChecked(),
            "nomination_type": self.nomination_type.currentText(),
        }

        # Add optional fields if they have values
        if self.mailing_address.toPlainText().strip():
            data["mailing_address"] = self.mailing_address.toPlainText().strip()
        if self.electoral_district.text().strip():
            data["electoral_district"] = self.electoral_district.text().strip()
        if self.polling_division.text().strip():
            data["polling_division"] = self.polling_division.text().strip()
        if self.gn_division.text().strip():
            data["gn_division"] = self.gn_division.text().strip()
        if self.registration_number.text().strip():
            data["registration_number"] = self.registration_number.text().strip()

        # Add nomination-specific fields
        if self.nomination_type.currentText() == "PARTY":
            if self.party_name.text().strip():
                data["party_name"] = self.party_name.text().strip()
            if self.party_secretary.text().strip():
                data["party_secretary_name"] = self.party_secretary.text().strip()
        else:
            if self.nominator_nic.text().strip():
                data["nominator_nic"] = self.nominator_nic.text().strip()

        try:
            response = api_client.post("/interface_a/candidates", data)
            if response.status_code == 201:
                result = response.json()
                QMessageBox.information(
                    self,
                    "✅ Success",
                    f"Candidate registered successfully!\n\nRegistration ID: {result.get('id', 'N/A')}"
                )
                self.reset_form()
            else:
                error_detail = response.json().get('detail', response.text)
                QMessageBox.critical(
                    self,
                    "❌ Registration Failed",
                    f"Failed to register candidate:\n\n{error_detail}"
                )
        except Exception as e:
            QMessageBox.critical(
                self,
                "❌ Error",
                f"An error occurred:\n\n{str(e)}"
            )
