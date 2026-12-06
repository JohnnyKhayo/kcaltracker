# Calorie Tracker

A simple Django web application that allows users to track their daily calorie intake.

## Features

- Add food items with calorie counts
- View today's food entries
- See total calories for the day
- Delete individual food items
- Reset the entire day
- Basic form validation

## Tech Stack

- Python 3.x
- Django
- PostgreSQL
- Tailwind CSS (via CDN)


## Local Setup

### 1. Clone the repository
```
git clone https://github.com/yourusername/calorie_counter.git
cd calorie_counter
```

### 2. Create and activate a virtual environment
```
bash
python -m venv venv
```
### Windows
```
venv\Scripts\activate
```
### macOS/Linux
```
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```
### 4. Set up environment variables
Copy the example file and fill in your values:

```bash
cp .env.example .env
Edit .env with your actual database credentials:
```

env
- SECRET_KEY=your-secret-key
- DEBUG=True
- DATABASE_NAME=calorie_counter_db
- DATABASE_USER=your_db_user
- DATABASE_PASSWORD=your_db_password
- DATABASE_HOST=localhost
- DATABASE_PORT=5432
- Note: Never commit the .env file. It is already listed in .gitignore.

### 5. Run migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create a superuser (optional)
```bash
python manage.py createsuperuser
```

### 7. Run the development server
```bash
python manage.py runserver
```
Visit http://127.0.0.1:8000/


## Project Structure
calorie_counter/
├── calorie_Counter/     # Project configuration
├── calorie_tracker/     # Main application
├── manage.py
├── requirements.txt
├── .env.example
└── README.md

## Deployment (Render)
1. Push your code to GitHub (make sure .env is not committed).
2. Create a new Web Service on Render.
3. Connect your GitHub repository.
4. Set the following environment variables in Render:
. SECRET_KEY
. DEBUG=False
. DATABASE_URL (from your Render PostgreSQL database)
5. Add a PostgreSQL database on Render and link it.
6. Set the build command: pip install -r requirements.txt
7. Set the start command: gunicorn calorie_Counter.wsgi

## License
This project is open source and available under the MIT License.
