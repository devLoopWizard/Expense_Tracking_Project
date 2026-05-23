# 💰 Expense Tracking System

A full-stack web application for tracking and analyzing personal expenses with an intuitive interface and powerful analytics.

## 📋 Table of Contents

- [Features](#features)
- [Tech Stack](#tech-stack)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Project Structure](#project-structure)
- [Configuration](#configuration)
- [Running the Application](#running-the-application)
- [API Endpoints](#api-endpoints)
- [Usage Guide](#usage-guide)
- [Troubleshooting](#troubleshooting)

## ✨ Features

### Frontend (Streamlit)
- 📝 **Add/Update Expenses**: Dynamically add multiple expenses for a specific date
- 🔄 **Two Update Modes**: 
  - Insert Only (append to existing expenses)
  - Update All (replace all expenses for a date)
- 📊 **Analytics Dashboard**: Visualize expense breakdown by category
- 📈 **Charts & Graphs**: Bar charts, pie charts, and detailed tables
- 🎨 **Responsive UI**: Clean and intuitive interface with emojis

### Backend (FastAPI)
- ✅ RESTful API with proper validation
- 🗄️ MySQL database integration
- 📅 Date-based expense filtering
- 📊 Analytics with category breakdown and percentages
- ⚡ Fast and efficient data handling

## 🛠️ Tech Stack

### Frontend
- **Streamlit** - Python web framework for data apps
- **Pandas** - Data manipulation and analysis
- **Plotly** - Interactive charts and visualizations
- **Requests** - HTTP client library

### Backend
- **FastAPI** - Modern Python web framework
- **Pydantic** - Data validation
- **MySQL Connector** - Database connection
- **Python 3.8+**

### Database
- **MySQL** - Relational database

## 📦 Prerequisites

Before you begin, ensure you have the following installed:

- Python 3.8 or higher
- MySQL Server
- pip (Python package manager)
- Virtual Environment (recommended)

## 🚀 Installation

### 1. Clone or Download the Project

```bash
cd ExpenseTracking
```

### 2. Create a Virtual Environment

```bash
# On Windows
python -m venv .venv
.venv\Scripts\activate

# On macOS/Linux
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

**If you don't have requirements.txt, install manually:**

```bash
pip install fastapi uvicorn streamlit pandas mysql-connector-python plotly pydantic python-multipart
```

### 4. Create MySQL Database

```bash
mysql -u root -p

# In MySQL console:
CREATE DATABASE expense_manager;

USE expense_manager;

CREATE TABLE expenses (
    id INT AUTO_INCREMENT PRIMARY KEY,
    expense_date DATE NOT NULL,
    amount DECIMAL(10, 2) NOT NULL,
    category VARCHAR(50) NOT NULL,
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### 5. Update Database Credentials

Edit your `Backend/server1.py` and update the database connection:

```python
db_helper = DatabaseHelper(
    host="localhost",
    user="root",           # Your MySQL username
    password="your_password",  # Your MySQL password
    database="expense_manager"
)
```

## 📁 Project Structure

```
ExpenseTracking/
├── Backend/
│   ├── server1.py          # FastAPI backend server
│   └── __init__.py
├── app.py                  # Streamlit frontend
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## ⚙️ Configuration

### Backend Configuration (server1.py)

Update the database connection settings:

```python
db_helper = DatabaseHelper(
    host="localhost",      # MySQL host
    user="root",          # MySQL username
    password="password",  # MySQL password
    database="expense_manager"  # Database name
)
```

### Frontend Configuration (app.py)

The API URL is set to:

```python
API_URL = "http://127.0.0.1:8000"
```

Change it if your backend is running on a different address.

## 🎯 Running the Application

### Terminal 1: Start the Backend (FastAPI)

```bash
# From ExpenseTracking directory
cd Backend
fastapi dev server1.py
```

The backend will run at: `http://127.0.0.1:8000`

**Check if it's working:**
- Open browser: `http://127.0.0.1:8000/docs` (API documentation)

### Terminal 2: Start the Frontend (Streamlit)

```bash
# From ExpenseTracking directory
streamlit run app.py
```

The frontend will run at: `http://localhost:8501`

## 📡 API Endpoints

### 1. Get Expenses by Date
```
GET /get_data/{expense_date}

Example: GET /get_data/2024-08-15

Response:
[
  {
    "expense_date": "2024-08-15",
    "amount": 500.50,
    "category": "Food",
    "notes": "Lunch"
  }
]
```

### 2. Insert Expenses (Append)
```
POST /get_expenses/{expense_date}

Example: POST /get_expenses/2024-08-15

Body:
[
  {
    "amount": 200.00,
    "category": "Rent",
    "notes": "House rent"
  }
]

Response: {"message": "Successfully inserted expenses"}
```

### 3. Update Expenses (Delete + Insert)
```
POST /get_data/{expense_date}

Example: POST /get_data/2024-08-15

Body:
[
  {
    "amount": 1200.00,
    "category": "Rent",
    "notes": "House rent"
  },
  {
    "amount": 500.00,
    "category": "Food",
    "notes": "Groceries"
  }
]

Response: {"message": "Updated 2 expense(s) for 2024-08-15"}
```

### 4. Get Analytics
```
POST /analytics

Body:
{
  "start_date": "2024-08-01",
  "end_date": "2024-08-31"
}

Response:
[
  {
    "category": "Food",
    "total": 2500.50,
    "percentage": 45.23
  },
  {
    "category": "Rent",
    "total": 1200.00,
    "percentage": 21.67
  }
]
```

### 5. Delete Expenses
```
DELETE /get_data/{expense_date}

Example: DELETE /get_data/2024-08-15

Response: {"message": "Deleted all expenses for 2024-08-15"}
```

## 📖 Usage Guide

### Tab 1: Add/Update Expenses

1. **Select Date** - Choose a date from the sidebar
2. **View Existing Expenses** - See all expenses for that date
3. **Add New Expenses**:
   - Enter Amount
   - Select Category
   - Add Notes
   - Click "❌ Remove" to delete a row
4. **Choose an Action**:
   - **➕ Add Another Expense** - Add more input rows
   - **📥 Insert Only** - Append new expenses to existing ones
   - **🔄 Update All** - Replace all expenses for that date

### Tab 2: Analytics

1. **Select Date Range**:
   - Start Date
   - End Date
2. **Click "🔍 Get Analytics"**
3. **View Results**:
   - **Metrics** - Total, Average, Number of Categories
   - **Bar Chart** - Visual breakdown by category
   - **Detailed Table** - Category, Amount, Percentage
   - **Pie Chart** - Distribution visualization

## 🐛 Troubleshooting

### Issue: "Connection refused" error

**Solution**: Make sure MySQL is running
```bash
# Windows
net start MySQL80

# macOS
brew services start mysql

# Linux
sudo systemctl start mysql
```

### Issue: "No module named 'fastapi'"

**Solution**: Install dependencies
```bash
pip install -r requirements.txt
```

### Issue: "Database expense_manager does not exist"

**Solution**: Create the database (see Installation step 4)

### Issue: "405 Method Not Allowed"

**Solution**: Check endpoint decorator (@app.post, @app.get, etc.) matches your request

### Issue: "422 Unprocessable Entity"

**Solution**: Verify request body format matches Pydantic model

### Issue: "st.pie_chart() not found"

**Solution**: Already fixed in the provided code (uses plotly)

### Issue: Backend running but frontend can't connect

**Solution**: Check API_URL in `app.py`:
```python
API_URL = "http://127.0.0.1:8000"  # Should match backend address
```

## 🎓 Learning Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [Pydantic Documentation](https://docs.pydantic.dev/)
- [MySQL Documentation](https://dev.mysql.com/doc/)

## 📧 Support

If you encounter any issues:

1. Check the Troubleshooting section
2. Verify database is running
3. Check both servers are started
4. Review error messages in terminal

## 📄 License

This project is open source and available for personal use.

## ✅ Checklist Before Running

- [ ] Python 3.8+ installed
- [ ] MySQL server installed and running
- [ ] Virtual environment created and activated
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Database created (`expense_manager`)
- [ ] Database credentials updated in `server1.py`
- [ ] Both servers configured to run on correct ports

---

**Happy Expense Tracking! 💰**

Built with ❤️ using FastAPI + Streamlit 