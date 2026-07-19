Django To-Do List CRUD API
This project is a clean and simple RESTful API built with Python,
the Django Web Framework, and Django REST Framework (DRF) to handle personal to-do list tasks.
It provides full CRUD operations, allowing you to create, read, update, and delete tasks dynamically.
The project comes equipped with a built-in browsable web interface for testing API endpoints directly in your browser,
alongside a fully configured Django Admin panel for direct database management.
Powered by an out-of-the-box SQLite setup, it serves as an efficient, lightweight backend workspace.
Getting Started
To get the application up and running locally, begin by cloning the repository to your machine and navigating into the project folder.
Next, initialize your virtual environment using python3 -m venv venv,
activate it with source venv/bin/activate,
and install the required dependencies by running pip install django djangorestframework.
With the environment set up, apply the structural updates to your local database by running python3 manage.py makemigrations
followed by python3 manage.py migrate.
Once the tables are successfully built, run python3 manage.py createsuperuser to create your administrator account credentials.
Finally, spin up the local development engine using python3 manage.py runserver.
With the server active, you can interact with the browsable API framework at [http://127.0.0.1:8000/api/tasks/](http://127.0.0.1:8000/api/tasks/)
or access your database administration dashboard at [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/).
