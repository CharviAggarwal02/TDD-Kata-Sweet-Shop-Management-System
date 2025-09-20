# TDD Kata: Sweet Shop Management System (FastAPI)

## Overview
This is a backend API for managing a Sweet Shop, built using **FastAPI**.  
It supports user registration, login, managing sweets, purchasing, and restocking.  
The project follows **Test-Driven Development (TDD)** principles and demonstrates clean coding practices.

---

## Features

### Authentication
- **Register**: `/api/auth/register`
- **Login**: `/api/auth/login`  
- JWT-based authentication to protect endpoints.

### Sweets Management
- Add a sweet: `/api/sweets` (Authenticated users)
- View all sweets: `/api/sweets`
- Search sweets: `/api/sweets/search`
- Update a sweet: `/api/sweets/{id}` (Authenticated users)
- Delete a sweet: `/api/sweets/{id}` (Admin only)

### Inventory Management
- **Purchase** a sweet: `/api/sweets/{id}/purchase` (Authenticated users)
- **Restock** a sweet: `/api/sweets/{id}/restock` (Admin only)

---

## Tech Stack
- **Backend**: FastAPI
- **Database**: SQLite (via SQLAlchemy)
- **Authentication**: JWT
- **Testing**: Pytest
- **Environment Management**: python-dotenv

---

## Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/CharviAggarwal02/TDD-Kata-Sweet-Shop-Management-System.git
cd TDD-Kata-Sweet-Shop-Management-System

git add README.md
git commit -m "Add project README with setup instructions"
git push
