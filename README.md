# MGNREGA District Dashboard

A web application to make MGNREGA (Mahatma Gandhi National Rural Employment Guarantee Act) district performance data accessible to rural Indians with low literacy.

## Features

- 🎯 Simple, visual interface for low-literacy users
- 📊 Interactive charts and graphs
- 📱 Mobile-responsive design
- 🗺️ Location-based district detection
- 💾 Local database for reliability (works offline)
- 🏛️ Admin panel for data management

## Tech Stack

- **Backend**: Django (Python)
- **Frontend**: HTML, CSS, JavaScript, Bootstrap 5
- **Charts**: Chart.js
- **Database**: SQLite (development) / PostgreSQL (production)

## Local Setup

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd mgnrega-dashboard
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations**
   ```bash
   python manage.py migrate
   ```

5. **Load sample data**
   ```bash
   python populate_data.py
   python manage.py add_gujarat
   ```

6. **Create superuser**
   ```bash
   python manage.py createsuperuser
   ```

7. **Run development server**
   ```bash
   python manage.py runserver
   ```

8. **Access the application**
   - Main site: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/

## Deployment

### Deploy to Render.com (Free)

1. Push your code to GitHub
2. Go to https://render.com/ and sign up
3. Click "New +" → "Web Service"
4. Connect your GitHub repository
5. Configure:
   - **Name**: mgnrega-dashboard
   - **Environment**: Python 3
   - **Build Command**: `./build.sh`
   - **Start Command**: `gunicorn mgnrega.wsgi:application`
6. Click "Create Web Service"
7. Your app will be live at: `https://mgnrega-dashboard.onrender.com`

### Deploy to PythonAnywhere (Free)

1. Sign up at https://www.pythonanywhere.com/
2. Upload your code or clone from GitHub
3. Create a new web app (Django)
4. Configure WSGI file
5. Run migrations and load data
6. Your app will be live at: `https://yourusername.pythonanywhere.com`

## Project Structure

```
mgnrega-dashboard/
├── manage.py
├── requirements.txt
├── mgnrega/              # Project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── dashboard/            # Main app
│   ├── models.py         # Database models
│   ├── views.py          # Business logic
│   ├── admin.py          # Admin interface
│   ├── urls.py           # URL routing
│   └── management/       # Custom commands
├── templates/            # HTML templates
│   └── dashboard/
│       ├── base.html
│       ├── index.html
│       └── district.html
└── static/              # CSS, JS, images
```

## Data Management

### Add New State

Create a management command similar to `add_gujarat.py`:

```bash
python manage.py add_<state_name>
```

### Import Data from API

Use the `services.py` module to fetch data from data.gov.in API:

```python
from dashboard.services import update_all_data
update_all_data('YOUR_API_KEY')
```

## Admin Panel

Access the admin panel at `/admin/` to:
- Add/edit states and districts
- Manage MGNREGA performance data
- View statistics
- Import bulk data

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project is open source and available under the MIT License.

## Contact

For questions or support, please contact [your-email@example.com]
