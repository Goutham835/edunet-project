# Smart Healthcare System
This is a web application that predicts the disease of the patient based on the symptoms entered by the user along with many other functionalities mentioned below. The complete application is developed using django framework.

# Steps to run the app
1. Clone the project:
   ```bash
   git clone https://github.com/DheerajSai6/smartHealthDiagnosis.git
   ```
2. Navigate to the project directory:
   ```bash
   cd smartHealthDiagnosis
   ```
3. Create a virtual environment and activate it:
   ```bash
   python -m venv venv
   .\venv\Scripts\activate  # For Windows
   source venv/bin/activate  # For macOS/Linux
   ```
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Apply migrations:
   ```bash
   python manage.py migrate
   ```
6. Create a new superuser for the admin:
   ```bash
   python manage.py createsuperuser
   ```
7. Run the development server to verify everything is working:
   ```bash
   python manage.py runserver
   ```

# Features
1. Predict disease based on the symptoms entered by the user.
2. Search nearby doctors.
3. Generate proper report in pdf format.
4. Print and share report.
5. Display symptoms and precautions for a particular disease.
6. Blog section.
7. Interactive frontend.
8. Fuzzy logic implemented in disease search functionality.
9. Login and signup, both by Google and manual registration.

# Dependencies
1. Django Framework.
2. Naive Bayes algorithm for predicting disease.
3. Gmail API for login.

