import sys
import os
from PyQt6.QtWidgets import QApplication

# Ensure shared modules are findable
current_dir = os.path.dirname(os.path.abspath(__file__))
root_dir = os.path.dirname(os.path.dirname(current_dir))
sys.path.append(root_dir)

from shared.utils.login_dialog import LoginDialog
from frontend.interface_b.vote_window import VoteWindow

def main():
    app = QApplication(sys.argv)
    
    # Login
    login = LoginDialog(title="Interface B - Voter Login")
    if login.exec() == 1: # Accepted
        window = VoteWindow()
        window.show()
        sys.exit(app.exec())
    else:
        sys.exit(0)

if __name__ == "__main__":
    main()
