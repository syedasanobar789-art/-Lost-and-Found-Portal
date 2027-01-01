🔍 LOST & FOUND PORTAL

A Smart Digital Campus Lost & Found Management System
![Lost and Found Dashboard](file_0000000055f0920bbb399547957205c6.jpg)

<p align="center">
  **REPORT • SEARCH • RECONNECT**
</p>The Lost and Found Portal is a web-based application developed to help college students report, search, and recover lost belongings easily. It provides a centralized platform where students can publish lost or found item details and connect with their respective owners.

This project is developed as an academic Database Management System (DBMS) project using Python Flask and MySQL.

---

✨ CORE FEATURES

- 👤 Student Registration & Login
- 🔍 Report Lost Items
- 🎁 Report Found Items
- 🔎 Search Lost and Found Items
- 📂 Item Categories
- 📊 Dashboard and Statistics
- 📋 Detailed Item Information
- 🗑️ Item Report Management

---

🛠️ TECHNOLOGIES USED

Technology| Purpose
HTML5| Frontend Structure
CSS3| Styling and Design
JavaScript| Frontend Functionality
Bootstrap| Responsive Interface
Python| Backend Programming
Flask| Web Framework
MySQL| Database Management
XAMPP| Local Database Server

---

🗄️ DATABASE MANAGEMENT SYSTEM

The application uses MySQL to store and manage student accounts and lost and found item information.

Main Database Tables

1. Users Table

- User ID
- Name
- Email
- Password Hash

2. Items Table

- Item ID
- User ID
- Item Name
- Status (Lost / Found)
- Category
- Location
- Date
- Description
- Contact Information

---

📁 PROJECT STRUCTURE

Lost-and-Found-Portal/
│
├── app.py
├── config.py
├── requirements.txt
├── README.md
├── readme-preview.png
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── error.html
│   ├── item_detail.html
│   └── items.html
│
├── static/
│   ├── css/
│   └── js/
│
└── database/
    └── lost_found_portal.sql

---

⚙️ INSTALLATION AND EXECUTION

Step 1: Prerequisites

Install Python, MySQL, XAMPP and Visual Studio Code.

Step 2: Clone Repository

git clone https://github.com/syedasanobar789-art/-Lost-and-Found-Portal.git

Step 3: Install Dependencies

pip install -r requirements.txt

Step 4: Configure Database

1. Start MySQL using XAMPP.
2. Open phpMyAdmin.
3. Import the SQL database file.
4. Configure database credentials in "config.py".

Step 5: Run Application

python app.py

Step 6: Open in Browser

http://127.0.0.1:5000

---

🚀 FUTURE ENHANCEMENTS

- 📸 Image Uploading for Lost and Found Items
- 📧 Email Notifications
- 🔐 Administrator Dashboard
- ✅ Item Ownership Verification
- 🔎 Advanced Search and Filtering
- 📱 Improved Mobile-Friendly Interface

---

🎯 PROJECT OBJECTIVE

The main objective of this project is to simplify lost and found item management within college campuses by providing a centralized, accessible and user-friendly digital platform.

---

👩‍💻 DEVELOPED BY

Syeda Sanobar

GitHub: "@syedasanobar789-art" (https://github.com/syedasanobar789-art)

Project: Lost and Found Portal for College Management

Domain: Database Management System (DBMS)

Backend: Python Flask

Database: MySQL

---

<p align="center">
  ⭐ **Making campus life easier by helping lost belongings find their way home.**
</p>
