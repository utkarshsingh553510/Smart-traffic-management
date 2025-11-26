# Smart Traffic Management System

A Flask-based web application that uses machine learning to predict traffic levels and analyze traffic patterns with a beautiful authentication system.

## Features

- **Beautiful Login System**: Modern glassmorphism design with animated gradients<img width="717" height="913" alt="Screenshot 2025-11-20 104142" src="https://github.com/user-attachments/assets/b37033b1-cc9c-48aa-bae4-7d958c2bed70" />

- **ML-Powered Predictions**: Random Forest classifier for traffic level prediction
- **Interactive Dashboard**: Real-time traffic trends and model performance metrics<img width="1663" height="891" alt="Screenshot 2025-11-20 104258" src="https://github.com/user-attachments/assets/174b056f-7adf-4d40-91e8-6f4272c4d9a1" />
- **Batch Processing**: CSV file upload for bulk prediction<img width="1783" height="874" alt="Screenshot 2025-11-20 104351" src="https://github.com/user-attachments/assets/4c6fbf0b-25ff-445f-83ef-523ae5750f88" />
s
- **Analytics**: Comprehensive traffic pattern analysis with interactive charts<img width="1853" height="892" alt="Screenshot 2025-11-20 104421" src="https://github.com/user-attachments/assets/510193ca-15fc-4394-a7d7-2d28db6eab5a" />

- **Secure Authentication**: User session management with demo accounts<img width="717" height="913" alt="Screenshot 2025-11-20 104142" src="https://github.com/user-attachments/assets/420fa1d4-f26d-4805-943b-9c11bc2dd337" />


## Demo Accounts
<img width="717" height="913" alt="Screenshot 2025-11-20 104142" src="https://github.com/user-attachments/assets/6880a9c9-fb84-4331-9653-ae117145bcad" />

- **Username**: `admin` | **Password**: `traffic123`
- **Username**: `demo` | **Password**: `demo123`
- **Username**: `manager` | **Password**: `manager456`

## Quick Start

### Prerequisites

- Python 3.11 or higher
- pip or uv package manager

### Installation

1. **Clone/Download** this project
2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
   Or with uv:
   ```bash
   uv add flask flask-login pandas numpy scikit-learn plotly joblib werkzeug gunicorn
   ```

3. **Set environment variable** (optional):
   ```bash
   export SESSION_SECRET="your-secret-key-here"
   ```

4. **Run the application**:
   ```bash
   python main.py
   ```
   Or with Gunicorn:
   ```bash
   gunicorn --bind 0.0.0.0:5000 --reload main:app
   ```

5. **Open your browser** to `http://localhost:5000`

## Project Structure

```
smart-traffic-system/
├── app.py                 # Main Flask application
├── main.py               # Application entry point
├── ml_model.py           # Machine learning model implementation
├── data_generator.py     # Synthetic data generation
├── models.py             # Data models
├── requirements.txt      # Python dependencies
├── README.md            # This file
├── templates/           # HTML templates
│   ├── base.html        # Base template with navigation
│   ├── login.html       # Beautiful login page
│   ├── index.html       # Dashboard
│   ├── predict.html     # Single prediction form
│   ├── batch_upload.html # Batch CSV upload
│   └── analytics.html   # Analytics and insights
└── static/             # Static assets
    ├── css/
    │   └── custom.css  # Custom styling
    └── js/
        └── main.js     # JavaScript functionality
```

## Technology Stack

- **Backend**: Flask, Flask-Login, Werkzeug
- **ML**: scikit-learn, pandas, numpy
- **Visualization**: Plotly.js
- **Frontend**: Bootstrap 5, Font Awesome
- **Security**: Password hashing, session management

## Traffic Prediction Model

The system uses a Random Forest classifier that predicts traffic levels based on:

- Vehicle count
- Hour of day (0-23)
- Day of week (0-6, Monday=0)
- Weather condition (0=Clear, 1=Rain, 2=Snow, 3=Fog)
- Road type (0=Highway, 1=Arterial, 2=Local, 3=Residential)

**Output**: Traffic level (Low, Normal, High, Heavy)

## API Endpoints

- `GET /login` - Login page
- `POST /login` - Authenticate user
- `GET /logout` - Logout user
- `GET /` - Dashboard (requires login)
- `GET,POST /predict` - Single prediction (requires login)
- `GET,POST /batch_upload` - Batch predictions (requires login)
- `GET /analytics` - Analytics page (requires login)
- `POST /api/retrain` - Retrain ML model (requires login)

## CSV Upload Format

For batch predictions, upload a CSV with these columns:

```csv
vehicle_count,hour,day_of_week,weather_condition,road_type
150,8,1,0,1
300,17,4,1,0
75,14,6,0,3
```

## Development

### Running in Development Mode

```bash
export FLASK_ENV=development
python main.py
```

### Model Retraining

The system automatically trains an initial model with synthetic data. You can retrain the model through the web interface or API.

### Adding New Users

Edit the `demo_users` dictionary in `app.py`:

```python
demo_users = {
    'your_username': User('id', 'your_username', generate_password_hash('your_password')),
}
```

## Production Deployment

1. Set strong `SESSION_SECRET` environment variable
2. Use a production WSGI server like Gunicorn
3. Consider using a real database for user management
4. Enable HTTPS
5. Set up proper logging

## License

MIT License - Feel free to use this project for learning and development.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## Support

For issues or questions, please check the code comments and documentation within the project files.
