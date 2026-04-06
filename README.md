# FastAPI Category-Product API

1. Install dependencies:
   pip install -r requirements.txt

2. Configure MySQL in database.py

3. Run server:
   uvicorn app.main:app --reload

4. API Docs:
   http://127.0.0.1:8000/docs

5. Features:
   - Category & Product CRUD
   - One-to-Many relationship
   - Pagination
  
Steps to run the application:
- create a virtual environment - python -m venv venv
- to activate environment - venv\Scripts\activate
- to install dependencies - pip install -r requirements.txt
- open mysql and create database and update connection string in database.py as per database name  
- to run the server - uvicorn app.main:app --reload
- open API docs - http://127.0.0.1:8000/docs

Database design details:
- Category table :
Column           Type                     Description
id           Integer (Primary Key)     Unique category ID
name         String                    Category name

- Product table :
Column                 Type                      Description
id               Integer (Primary Key)        Unique product ID
name             String                       Product name
price            Integer                      Product price
category_id      Integer (Foreign Key)        Reference to category
