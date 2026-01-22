# SpendWise: Smart Expense Tracker 📊

SpendWise is a professional-grade personal finance dashboard built using **Python (Flask)** and **Tailwind CSS**. It helps users "pack and store" their financial data securely while providing real-time visual feedback on budget usage.

## 🚀 Key Features
- **User Authentication:** Secure Login/Register system with password hashing (Werkzeug).
- **Data Isolation:** Users can only see and manage their own expenses.
- **Budget Tracking:** A dynamic, colorful progress bar that updates as expenses are added.
- **CRUD Operations:** Full ability to Create, Read, and Delete expense records.
- **Responsive Design:** Professional UI built with Tailwind CSS, fully mobile-responsive.

## 🛠️ Tech Stack
- **Backend:** Python 3.x, Flask
- **Database:** SQLite (SQLAlchemy ORM)
- **Frontend:** HTML5, Tailwind CSS, Chart.js (for future analytics)
- **Security:** PBKDF2 Password Hashing

## 📦 Installation & Setup
1. **Clone the project** or download the folder.
2. **Install dependencies:**
   ```bash
   pip install flask flask-sqlalchemy