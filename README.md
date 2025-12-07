# Secure Election Portal (POC)

A secure, modular election management system migrated from Django to a modern **FastAPI (Backend)** + **PyQt6 (Desktop Frontend)** architecture.

## 🚀 Overview

This system is designed to handle the core functions of an election process with a strong focus on security, separation of concerns, and data integrity.

### Key Components
1.  **Backend (FastAPI)**: REST API handling authentication, business logic, encryption, and database interactions.
2.  **Interface A (Registration)**: Desktop app for the **Registrar** to register candidates.
3.  **Interface B (Voting)**: Desktop app for **Voters** to cast encrypted votes.
4.  **Interface C (Results)**: Desktop app for the **Commissioner** to decrypt and view election results.

## 🛡️ Security Features
-   **JWT Authentication**: Secure access token management with automatic expiration.
-   **Role-Based Access Control (RBAC)**: Strict permission checks (Admin, Registrar, Voter, Commissioner).
-   **Vote Encryption**: All votes are encrypted using **Fernet (symmetric encryption)** before storage. They can only be decrypted by the Results interface (Interface C).
-   **No Direct Database Access**: Frontend apps communicate ONLY via the secure API.
-   **Input Validation**: Strict schema validation using **Pydantic V2**.

## 🛠️ Tech Stack
-   **Language**: Python 3.10+
-   **Backend**: FastAPI, Uvicorn
-   **Database**: MongoDB (via Motor async driver)
-   **Frontend**: PyQt6 (Desktop GUI)
-   **Security**: Passlib (hashing), Python-Jose (JWT), Cryptography (Fernet)

## ⚙️ Installation

1.  **Prerequisites**:
    -   Python 3.10 or higher.
    -   MongoDB installed and running locally.

2.  **Clone/Setup**:
    ```bash
    # Install dependencies
    pip install -r requirements.txt
    ```

3.  **Environment Setup**:
    -   Rename `.env.sample` to `.env` (if not already done).
    -   The system includes a script to generate keys automatically if needed (already configured in this setup).

4.  **Database Initialization**:
    ```bash
    python backend/init_db.py
    ```

5.  **Create Admin User**:
    ```bash
    python -m backend.create_admin
    ```
    *Default credentials: `admin` / `admin`*

## 🏃‍♂️ How to Run

### 1. Start the Backend Server
The backend must be running for any interface to work.
```bash
python run_backend.py
```
*API Docs available at: [http://localhost:8000/docs](http://localhost:8000/docs)*

### 2. Run the Interfaces (Open in new terminals)

*   **Interface A (Candidate Registration)**
    ```bash
    python frontend/interface_a/main.py
    ```
    *Login with Admin or Registrar credentials.*

*   **Interface B (Voting Interface)**
    ```bash
    python frontend/interface_b/main.py
    ```
    *Login with Voter credentials (or Admin for testing).*

*   **Interface C (Results Dashboard)**
    ```bash
    python frontend/interface_c/main.py
    ```
    *Login with Commissioner credentials (or Admin for testing).*

## 📂 Project Structure

```
├── backend/            # FastAPI Application
│   ├── core/           # Config & Settings
│   ├── models/         # Database Models (ODM)
│   ├── routers/        # API Endpoints
│   ├── security/       # Auth & Cryptography
│   ├── services/       # Business Logic
│   └── main.py         # App Entry Point
├── frontend/           # PyQt6 Applications
│   ├── interface_a/    # Registration App
│   ├── interface_b/    # Voting App
│   └── interface_c/    # Results App
├── shared/             # Common Code
│   ├── schemas/        # Pydantic Schemas (Request/Response)
│   └── utils/          # API Client & Helpers
└── requirements.txt    # Dependencies
```

## ⚠️ Troubleshooting
-   **ModuleNotFoundError**: Ensure you are running commands from the root directory. If using a virtual environment within a restricted shell (like PowerShell restricted mode), try using `python -m uvicorn ...` or the provided `python run_backend.py`.
-   **MongoDB Connection Error**: Ensure MongoDB service is started (`mongod`).
-   **Port 8000 in use**: Check if another instance of the backend is running.
