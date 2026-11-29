EX.NO:07 JAVASCRIPT-BASED DRAWING APPLICATION (DJANGO BACKEND)

Run in Windows VS Code terminal:

1. Open this folder in VS Code.
2. Create virtual environment:
   py -m venv .venv
3. Activate it:
   .venv\Scripts\activate
4. Install requirements:
   pip install -r requirements.txt
5. Create database tables:
   py manage.py makemigrations drawingapp
   py manage.py migrate
6. Start server:
   py manage.py runserver
7. Open in browser:
   http://127.0.0.1:8000/

Features: draw Line/Rectangle/Circle, choose color and stroke width, clear canvas,
save drawing records in Django SQLite database and load saved drawings.

The application is a learning/demo project. Debug mode and development secret key
are not suitable for production deployment.
