# 🔒 Shadow Sentence Generator – Django (Task 4)

This project is developed as **Task-4** of my internship assignment.  
It demonstrates how to build a **Django function (view)** that generates a **shadow sentence** based on a user-defined character length.

---

## 🎯 Task Requirement

> **Build a Django Function which can make a shadow sentence after taking input of character length.**

A **shadow sentence** means:
- Show only the first **N characters**
- Hide the remaining characters using `*`

---

## 🧠 What is a Shadow Sentence?

A shadow sentence partially masks a string to hide sensitive information.

### Example

**Input Sentence**
Django is powerful

**Output (Shadow Sentence)**
Django***********

🌐 Available URL
✅ Main Page (Shadow Generator)
http://127.0.0.1:8000/


This page:

Accepts sentence input

Accepts visible character length

Displays the generated shadow sentence

🧪 How to Run the Project
1️⃣ Install Django
pip install django

2️⃣ Apply migrations
python manage.py migrate

3️⃣ Run the server
python manage.py runserver

4️⃣ Open in browser
http://127.0.0.1:8000/
