🔍 LOST & FOUND PORTAL

A Digital Lost and Found Management System for College Campuses
![Lost and Found Dashboard](file_0000000055f0920bbb399547957205c6.jpg)
<p align="center">
  <b>REPORT | SEARCH | RECONNECT</b>
</p>Project Overview

The Lost and Found Portal is a web-based application designed to simplify the process of reporting, tracking, and recovering lost belongings within college campuses.

The platform provides a centralized digital environment where students can report lost items, register found belongings, browse available reports, and access relevant item information. By digitizing the traditional lost and found process, the system aims to improve accessibility, communication, and the overall management of misplaced belongings.

This project is developed as an academic Database Management System (DBMS) project, integrating a Python Flask backend with a MySQL database and a web-based frontend.

---

Key Features

The application provides the following functionalities:

- User Registration and Authentication: Allows students to create accounts and access the portal.
- Lost Item Reporting: Enables users to submit detailed information about missing belongings.
- Found Item Reporting: Allows users to register items they have discovered on campus.
- Item Search: Provides functionality to search and browse reported items.
- Category Management: Organizes item reports based on their categories.
- Dashboard: Provides an overview of lost and found item information.
- Item Details: Displays detailed information about individual reports.
- Report Management: Supports management of submitted item reports.

---

Technology Stack

Technology| Application
HTML5| Frontend Structure
CSS3| User Interface Design
JavaScript| Frontend Interactivity
Bootstrap| Responsive Web Design
Python| Backend Programming
Flask| Backend Web Framework
MySQL| Relational Database
XAMPP| Local Database Environment

---

Database Architecture

The application uses MySQL as its relational database management system to store and organize user information and item reports.

Primary Database Tables

1. Users Table

Stores registered user information.

- User ID
- Name
- Email
- Password Hash

2. Items Table

Stores information about reported lost and found belongings.

- Item ID
- User ID
- Item Name
- Item Status
- Category
- Location
- Date
- Description
- Contact Information

The database connects user accounts with their submitted item reports to maintain organized records.

---

Project Structure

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

Installation and Setup

Follow these steps to configure and run the application locally.

1. Prerequisites

Ensure that the following software is installed:

- Python 3.10 or later
- MySQL Database
- XAMPP
- Visual Studio Code
- Git

2. Clone the Repository

git clone https://github.com/syedasanobar789-art/-Lost-and-Found-Portal.git
cd -Lost-and-Found-Portal

3. Install Dependencies

Install the required Python packages:

pip install -r requirements.txt

4. Configure the Database

1. Start MySQL using the XAMPP Control Panel.
2. Open phpMyAdmin.
3. Import the provided SQL database file.
4. Configure the database connection settings in "config.py".
5. Ensure the database name and connection credentials are correct.

5. Run the Application

Start the Flask development server:

python app.py

6. Access the Application

Open the following address in your browser:

http://127.0.0.1:5000

---

Future Enhancements

The following improvements can be considered for future versions:

- Image uploads for lost and found item reports.
- Automated email notifications.
- Administrative dashboard and user management.
- Item ownership verification and claim requests.
- Advanced search and filtering capabilities.
- Improved mobile responsiveness.
- Automated matching of lost and found item descriptions.

---

Project Objective

The primary objective of this project is to develop an efficient and accessible digital solution for managing lost and found belongings within educational institutions.

By providing a centralized reporting and searching platform, the system aims to reduce the difficulties associated with recovering misplaced items and improve campus-level communication.

---

Developed By

Syeda Sanobar

GitHub: "syedasanobar789-art" (https://github.com/syedasanobar789-art)

Project Title: Lost and Found Portal for College Management

Project Domain: Database Management System

Backend: Python Flask

Database: MySQL

---

<p align="center">
  <b>Connecting people with their lost belongings through technology.</b>
</p>
