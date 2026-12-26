# # Banking System in Python

A lightweight, interactive CLI (Command Line Interface) Banking System application built using Object-Oriented Programming (OOP) principles in Python. This project simulates essential bank operations such as creating accounts, checking details, managing money deposits and withdrawals with basic identity verification, checking balances, and reviewing recent transaction histories.

## 🚀 Features

- **Create Account**: Register new users with essential details like Name, Phone Number, Gender, and Age/DOB.
- **Preview and Confirm**: Verify user details before finalizing account generation.
- **Unique Account Numbers**: Auto-generates incremental, unique account numbers (starting at `1001`).
- **Secure Deposits & Withdrawals**: Protects operations with a basic name verification check prior to executing financial transactions.
- **Transaction History**: Logs and tracks the history of individual deposits and withdrawals (including timestamps and balances).
- **Mini Statement**: Displays the last 5 transactions in reverse chronological order.

---

## 🛠️ Tech Stack & Concepts Used

- **Language**: Python 3.x
- **Concepts**:
  - Object-Oriented Programming (OOP) - encapsulation via classes `Account` and `BankSystem`.
  - Data Structures (Dictionaries, Lists, String processing).
  - Exception Handling (Error handling for invalid input types).
  - Standard Libraries: `datetime` for timestamps.

---

## 📦 Getting Started

### Prerequisites
- Python 3.x installed on your machine.

### Running the Application

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/banking-system-python.git
   cd banking-system-python
   ```

2. Run the Python file:
   ```bash
   python banking_system.py
   ```

---

## 🖥️ Usage Guide

Upon starting the script, you will be presented with the interactive menu:

```text
****************************************
         BANKING SYSTEM MENU
****************************************
1. Create Account
2. Check Account Details
3. Deposit Money
4. Withdraw Money
5. Check Balance
6. See Last 5 Transactions
7. Exit
****************************************
```

### Example Flow:
1. Choose option `1` to create an account and fill in details.
2. Note down your unique Account Number (e.g., `1001`).
3. Choose option `3` to deposit money into account `1001` (requires name confirmation).
4. Choose option `6` to see your transaction receipt.

---

## 📂 Code Structure

* **`Account` Class**: Manages account attributes, deposits, withdrawals, and individual transaction histories.
* **`BankSystem` Class**: Manages system-level operations, stores multiple accounts, and controls CLI-level inputs & validations.
* **`main()` Function**: Hosts the persistent menu-driven runtime loop.

---

## 📄 License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
