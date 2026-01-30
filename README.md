How to Run Locally
Clone the repository.
Install dependencies: pip install -r requirements.txt.
Create a .env file from 
.env.example
.
Run migrations: python manage.py migrate.
Start the server: python manage.py runserver.
Deployment to Render
Connect your GitHub repository to Render.
Select Web Service.
Use the following settings:
Runtime: Python 3
Build Command: pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate
Start Command: gunicorn finproject.wsgi
Add Environment Variables:
SECRET_KEY
DEBUG=False
STRIPE_PUBLIC_KEY
STRIPE_SECRET_KEY
ALLOWED_HOSTS=<your-render-url>
"""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
