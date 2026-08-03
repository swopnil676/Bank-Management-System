# 🏦 Bank Management System

A **Python-based Bank Management System** developed to manage customer accounts and perform basic banking operations through a simple command-line interface. The project follows a **modular architecture** using Object-Oriented Programming (OOP) and CSV-based persistent storage for efficient account management.

---

# 📌 Overview

This project provides a menu-driven banking application where users can create accounts, manage customer information, perform banking transactions, and store account records using CSV files. The modular design separates business logic, file handling, and account management for better maintainability.

---

# ✨ Features

* 👤 Create new bank accounts
* 📄 View all customer accounts
* 🔍 Search accounts
* ✏️ Update account information
* 🗑️ Delete accounts
* 💰 Deposit money
* 💸 Withdraw money
* 🔄 Balance management
* 💾 CSV-based persistent storage
* ⚠️ Input validation and error handling

---

# 🛠️ Technologies Used

* **Python**
* **Object-Oriented Programming (OOP)**
* **CSV File Handling**
* **Command-Line Interface (CLI)**
* **Modular Programming**

---

# 📁 Project Structure

```text
Bank-Management-System/
│
├── account.py          # Account model
├── accounts.csv        # Customer account database
├── file_handler.py     # CSV file handling
├── operations.py       # Banking operations
├── main.py             # Application entry point
└── README.md
```

---

# 📖 Workflow

```text
Program Start
      │
      ▼
main.py
      │
      ▼
Load accounts.csv
      │
      ▼
Display Main Menu
      │
      ▼
User Selects Operation
      │
      ├── Create Account
      ├── View Accounts
      ├── Search Account
      ├── Deposit Money
      ├── Withdraw Money
      ├── Update Account
      ├── Delete Account
      └── Exit
      │
      ▼
operations.py
      │
      ▼
Update Account Data
      │
      ▼
Save Changes to accounts.csv
      │
      ▼
Return to Main Menu
```

---

# 🚀 How to Run

### 1. Clone the Repository

```bash
git clone YOUR_REPOSITORY_URL
```

### 2. Open the Project

```bash
cd Bank-Management-System
```

### 3. Run the Application

```bash
python main.py
```

---

# 🔄 Data Flow

```text
accounts.csv
      ▲
      │
      ▼
file_handler.py
      │
      ▼
operations.py
      │
      ▼
account.py
      │
      ▼
main.py (CLI)
```

---

# 📂 Module Responsibilities

### 📄 account.py

* Defines the Account class
* Stores customer and account details

### 📄 file_handler.py

* Reads account data from CSV
* Writes updated account data back to CSV
* Handles data persistence

### 📄 operations.py

* Implements banking operations
* Handles deposits, withdrawals, updates, searches, and deletions

### 📄 main.py

* Entry point of the application
* Displays the menu
* Accepts user input
* Calls appropriate banking operations

### 📄 accounts.csv

* Stores all customer account information
* Automatically updated whenever changes are made

---

# 🔮 Future Improvements

* 🗄️ MySQL / SQLite database integration
* 🔐 Secure login and PIN authentication
* 💳 Fund transfer between accounts
* 📊 Transaction history
* 🧾 Account statement generation
* 🖥️ GUI using Tkinter or PyQt
* 🌐 Web-based banking application

---

# 👨‍💻 Author

**Swopnil Biswas**

B.Tech – Electronics & Communication Engineering

---

⭐ **A practical Python project built to strengthen Object-Oriented Programming, CSV file handling, modular programming, and real-world banking application development.**
