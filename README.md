    # ecommerce_project (Basic Django Mini E-commerce)
    ## Quick start (run in VS Code terminal)
    1. Create virtual env and activate:
       ```bash
       python -m venv venv
       # Windows
       venv\Scripts\activate
       # mac/linux
       source venv/bin/activate
       ```
    2. Install requirements:
       ```bash
       pip install -r requirements.txt
       ```
    3. Create MySQL database `ecommerce_db` and ensure MySQL server is running.
       Example SQL (use your MySQL client):
       ```sql
       CREATE DATABASE ecommerce_db CHARACTER SET utf8mb4;
       ```
    4. Migrate and create superuser:
       ```bash
       python manage.py makemigrations
       python manage.py migrate
       python manage.py createsuperuser
       ```
    5. Run server:
       ```bash
       python manage.py runserver
       ```
    6. Open http://127.0.0.1:8000/ in your browser. Admin: http://127.0.0.1:8000/admin/

Database credentials in settings.py are set to user=root and password=admin123.
