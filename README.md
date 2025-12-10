# from project root
& "C:\Users\Dheeraj Sai\AppData\Local\Programs\Python\Python314\python.exe" manage.py collectstatic --noinput
# stop the running server (Ctrl+C in that terminal) then restart:
& "C:\Users\Dheeraj Sai\AppData\Local\Programs\Python\Python314\python.exe" manage.py runserver 0.0.0.0:8000# Smart Healthcare System Diagnosis

## Project Overview
The Smart Healthcare System Diagnosis is a Django-based web application designed to predict diseases and manage healthcare data efficiently.

---

## Instructions for Your Friend

### After Receiving the ZIP File:

1. **Extract the ZIP File**:
   - Unzip the project folder to your desired location.

2. **Set Up a Virtual Environment**:
   - Open a terminal and navigate to the project folder.
   - Create a virtual environment:
     ```
     python -m venv venv
     ```
   - Activate the virtual environment:
     - On Windows:
       ```
       .\venv\Scripts\activate
       ```

3. **Install Dependencies**:
   - Install the required dependencies:
     ```
     pip install -r requirements.txt
     ```

4. **Run Migrations**:
   - Apply database migrations:
     ```
     python manage.py migrate
     ```

5. **Start the Server**:
   - Run the development server:
     ```
     python manage.py runserver
     ```

6. **Access the Application**:
   - Open a web browser and go to `http://127.0.0.1:8000/`.

---

## Notes
- The `db.sqlite3` file is included for convenience. If you want to start with a fresh database, delete `db.sqlite3` and run migrations again.
- Ensure Python is installed on your system before proceeding with the setup.

