# Installation Guide for VS Code

## Method 1: Quick Setup (Recommended)

1. **Download all files** from this project
2. **Open VS Code** and create a new folder called `smart-traffic-system`
3. **Copy all files** into this folder
4. **Open terminal** in VS Code (Ctrl+` or View → Terminal)
5. **Install dependencies**:
   ```bash
   python setup.py
   ```
6. **Run the application**:
   ```bash
   python main.py
   ```

## Method 2: Manual Installation

1. **Create project folder**:
   ```bash
   mkdir smart-traffic-system
   cd smart-traffic-system
   ```

2. **Install Python packages**:
   ```bash
   pip install Flask==3.0.0 Flask-Login==0.6.3 Werkzeug==3.0.1
   pip install pandas==2.1.4 numpy==1.26.2 scikit-learn==1.3.2
   pip install plotly==5.17.0 joblib==1.3.2 gunicorn==21.2.0
   ```

3. **Copy all project files** to this folder

4. **Run the application**:
   ```bash
   python main.py
   ```

## Method 3: Virtual Environment (Best Practice)

1. **Create virtual environment**:
   ```bash
   python -m venv traffic_env
   ```

2. **Activate virtual environment**:
   - Windows: `traffic_env\Scripts\activate`
   - Mac/Linux: `source traffic_env/bin/activate`

3. **Install dependencies**:
   ```bash
   python setup.py
   ```

4. **Run application**:
   ```bash
   python main.py
   ```

## Troubleshooting

### Common Issues:

1. **ModuleNotFoundError**: Run `python setup.py` to install missing packages

2. **Port already in use**: Change port in `main.py`:
   ```python
   app.run(host='0.0.0.0', port=5001, debug=True)
   ```

3. **Permission errors**: Run terminal as administrator or use `sudo` (Mac/Linux)

## VS Code Extensions (Optional)

Install these VS Code extensions for better development experience:

- **Python** (Microsoft)
- **Python Docstring Generator**
- **HTML CSS Support**
- **Bootstrap 5 Quick Snippets**
- **Jinja** (for template syntax highlighting)

## File Structure

Ensure you have all these files:

```
smart-traffic-system/
├── app.py                 # Main Flask application
├── main.py               # Entry point
├── run.py                # Alternative runner
├── setup.py              # Dependency installer
├── ml_model.py           # ML model
├── data_generator.py     # Data generation
├── models.py             # Data models
├── README.md             # Documentation
├── INSTALL.md            # This file
├── templates/            # HTML templates
│   ├── base.html
│   ├── login.html
│   ├── index.html
│   ├── predict.html
│   ├── batch_upload.html
│   └── analytics.html
└── static/              # CSS/JS files
    ├── css/
    │   └── custom.css
    └── js/
        └── main.js
```

## First Run

1. Open browser to `http://localhost:5000`
2. You'll see the beautiful login page
3. Use demo credentials:
   - **Username**: admin
   - **Password**: traffic123
4. Explore the dashboard, predictions, and analytics!

## Development Tips

- Use `python run.py` for development mode
- Use `python run.py prod` for production mode
- Check console for any error messages
- The ML model trains automatically on first run