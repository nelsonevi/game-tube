# CSC1025 Project 2 – GameTube

## Overview
GameTube is a Django-based web application that allows users to explore, review, and manage gaming YouTube channels. The platform focuses on popular gaming creators such as Jacksepticeye, Markiplier, PewDiePie, and others.

The project demonstrates the use of Django for building dynamic, database-driven websites with user interaction and modern UI design.

---

## Key Django Concepts Demonstrated

- Models and database relationships  
- Function-based and class-based views  
- Template inheritance and dynamic rendering  
- Django ORM (filtering, sorting, aggregation)  
- Pagination using Django Paginator  
- Form handling and validation  
- User authentication system  
- Static and media file handling  

---

## Advanced Features

- Search and filtering using GET requests  
- Sorting using `order_by()`  
- Aggregation using `Avg()`  
- Pagination with dynamic page navigation  
- Conditional template rendering  
- Dynamic UI updates based on user authentication  

---

## Project Structure

- **channels app** – core functionality (channels, categories, reviews)  
- **accounts app** – user authentication  
- **pages app** – static pages (contact, references)

---

## Technologies Used

- Python
- Django
- SQLite
- HTML / CSS
- Bootstrap (CDN)
- Git & GitLab

---

## Setup Instructions

1. Clone the repository

   ```bash
   git clone https://gitlab.computing.dcu.ie/nelson.idowu2/2026-csc-1025-project-02.git
2. Navigate into the project directory
   ```bash
   cd 2026-csc1025-project02
   cd project2
   cd projectroot2
3. Start the development server
   ```bash
   python manage.py runserver
4. Open in browser
   ```bash
   http://127.0.0.1:8000/
---

## Admin Login

### Username: 
```
admin
```
### Password: 
```
computing
```


---
## Development Approach

This project follows a simplified Agile approach:

- Tasks managed using Trello
- Development using Git branches (`dev` and `feature/*`)
- Regular commits to track progress

---

## Git Workflow

- `main` – stable version
- `dev` – development branch
- `feature/*` – individual features

---

## References

All references used in this project are listed on the website’s references page, including:

- Django documentation
- W3Schools
- Bootstrap
- Wikipedia
- Official YouTube channels
- Dcu notes

---

## Project Overview

This project demonstrates the ability to design and implement a dynamic web application using Django, incorporating both core and advanced features such as data handling, user interaction, and modern UI design.

---

## Author

- Name: Nelson Idowu
- Student ID: 25083
- Group ID: 321
- Module: CSC1025 Developing Internet Applications