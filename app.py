import os
import logging
from flask import Flask, render_template, request, jsonify, redirect, url_for, flash, session
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from werkzeug.middleware.proxy_fix import ProxyFix
from werkzeug.security import check_password_hash, generate_password_hash
import pandas as pd
import numpy as np
from ml_model import TrafficPredictor
from data_generator import generate_sample_data
import plotly.graph_objs as go
import plotly.utils
import json

# Configure logging
logging.basicConfig(level=logging.DEBUG)

# Create Flask app
app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "traffic-prediction-secret-key")
app.wsgi_app = ProxyFix(app.wsgi_app, x_proto=1, x_host=1)

# Initialize Flask-Login
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'
login_manager.login_message = 'Please log in to access the traffic management system.'
login_manager.login_message_category = 'info'

# Simple User class for demo purposes
class User(UserMixin):
    def __init__(self, id, username, password_hash):
        self.id = id
        self.username = username
        self.password_hash = password_hash

# Demo users (in production, this would be a database)
demo_users = {
    'admin': User('1', 'admin', generate_password_hash('traffic123')),
    'demo': User('2', 'demo', generate_password_hash('demo123')),
    'manager': User('3', 'manager', generate_password_hash('manager456'))
}

@login_manager.user_loader
def load_user(user_id):
    for user in demo_users.values():
        if user.id == user_id:
            return user
    return None

# Initialize ML model
predictor = TrafficPredictor()

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Login page"""
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        remember = bool(request.form.get('remember_me'))
        
        # Check if user exists and password is correct
        user = demo_users.get(username)
        if user and check_password_hash(user.password_hash, password):
            login_user(user, remember=remember)
            next_page = request.args.get('next')
            if not next_page or not next_page.startswith('/'):
                next_page = url_for('index')
            flash(f'Welcome back, {user.username}!', 'success')
            return redirect(next_page)
        else:
            flash('Invalid username or password. Please try again.', 'error')
    
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    """Logout user"""
    username = current_user.username
    logout_user()
    flash(f'You have been logged out successfully, {username}.', 'info')
    return redirect(url_for('login'))

@app.route('/')
@login_required
def index():
    """Main dashboard page"""
    try:
        # Generate sample data for visualization
        sample_data = generate_sample_data(days=30)
        
        # Create traffic trend chart
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=sample_data['timestamp'],
            y=sample_data['vehicle_count'],
            mode='lines+markers',
            name='Vehicle Count',
            line=dict(color='#0d6efd')
        ))
        
        fig.update_layout(
            title='Traffic Trends (Last 30 Days)',
            xaxis_title='Date',
            yaxis_title='Vehicle Count',
            template='plotly_dark',
            height=400
        )
        
        traffic_chart = json.dumps(fig, cls=plotly.utils.PlotlyJSONEncoder)
        
        # Get model metrics if available
        metrics = predictor.get_model_metrics()
        
        return render_template('index.html', 
                             traffic_chart=traffic_chart, 
                             metrics=metrics)
    except Exception as e:
        logging.error(f"Error in index route: {str(e)}")
        flash('Error loading dashboard data', 'error')
        return render_template('index.html', traffic_chart=None, metrics=None)

@app.route('/predict', methods=['GET', 'POST'])
@login_required
def predict():
    """Single prediction page"""
    if request.method == 'POST':
        try:
            # Get form data
            vehicle_count = float(request.form.get('vehicle_count', 0))
            hour = int(request.form.get('hour', 0))
            day_of_week = int(request.form.get('day_of_week', 0))
            weather_condition = int(request.form.get('weather_condition', 0))
            road_type = int(request.form.get('road_type', 0))
            
            # Validate input
            if vehicle_count < 0 or hour < 0 or hour > 23 or day_of_week < 0 or day_of_week > 6:
                flash('Please enter valid input values', 'error')
                return render_template('predict.html')
            
            # Make prediction
            features = [vehicle_count, hour, day_of_week, weather_condition, road_type]
            prediction, confidence = predictor.predict_single(features)
            
            # Map prediction to traffic level
            traffic_levels = {0: 'Low', 1: 'Normal', 2: 'High', 3: 'Heavy'}
            traffic_colors = {0: 'success', 1: 'info', 2: 'warning', 3: 'danger'}
            
            result = {
                'prediction': traffic_levels[prediction],
                'confidence': round(confidence * 100, 2),
                'color': traffic_colors[prediction],
                'features': {
                    'vehicle_count': vehicle_count,
                    'hour': hour,
                    'day_of_week': day_of_week,
                    'weather_condition': weather_condition,
                    'road_type': road_type
                }
            }
            
            return render_template('predict.html', result=result)
            
        except ValueError as e:
            logging.error(f"Validation error: {str(e)}")
            flash('Please enter valid numeric values', 'error')
        except Exception as e:
            logging.error(f"Prediction error: {str(e)}")
            flash('Error making prediction. Please try again.', 'error')
    
    return render_template('predict.html')

@app.route('/batch_upload', methods=['GET', 'POST'])
@login_required
def batch_upload():
    """Batch prediction upload page"""
    if request.method == 'POST':
        try:
            if 'file' not in request.files:
                flash('No file selected', 'error')
                return redirect(request.url)
            
            file = request.files['file']
            if file.filename == '':
                flash('No file selected', 'error')
                return redirect(request.url)
            
            if file and file.filename.endswith('.csv'):
                # Read CSV data
                df = pd.read_csv(file)
                
                # Validate required columns
                required_columns = ['vehicle_count', 'hour', 'day_of_week', 'weather_condition', 'road_type']
                if not all(col in df.columns for col in required_columns):
                    flash(f'CSV must contain columns: {", ".join(required_columns)}', 'error')
                    return redirect(request.url)
                
                # Make batch predictions
                predictions = predictor.predict_batch(df[required_columns].values)
                
                # Add predictions to dataframe
                traffic_levels = {0: 'Low', 1: 'Normal', 2: 'High', 3: 'Heavy'}
                df['predicted_traffic_level'] = [traffic_levels[p] for p in predictions]
                
                # Create visualization
                traffic_counts = df['predicted_traffic_level'].value_counts()
                
                fig = go.Figure(data=[
                    go.Bar(
                        x=traffic_counts.index,
                        y=traffic_counts.values,
                        marker_color=['#198754', '#0dcaf0', '#ffc107', '#dc3545']
                    )
                ])
                
                fig.update_layout(
                    title='Batch Prediction Results',
                    xaxis_title='Traffic Level',
                    yaxis_title='Count',
                    template='plotly_dark',
                    height=400
                )
                
                results_chart = json.dumps(fig, cls=plotly.utils.PlotlyJSONEncoder)
                
                # Convert results to list of dictionaries for display
                results = df.to_dict('records')
                
                return render_template('batch_upload.html', 
                                     results=results, 
                                     results_chart=results_chart,
                                     total_predictions=len(results))
            else:
                flash('Please upload a CSV file', 'error')
                
        except Exception as e:
            logging.error(f"Batch upload error: {str(e)}")
            flash('Error processing file. Please check the format and try again.', 'error')
    
    return render_template('batch_upload.html')

@app.route('/analytics')
@login_required
def analytics():
    """Analytics and model performance page"""
    try:
        # Generate sample data for analytics
        sample_data = generate_sample_data(days=90)
        
        # Traffic level distribution chart
        traffic_counts = sample_data['traffic_level'].value_counts()
        
        fig1 = go.Figure(data=[
            go.Pie(
                labels=['Low', 'Normal', 'High', 'Heavy'],
                values=[traffic_counts.get(i, 0) for i in range(4)],
                marker_colors=['#198754', '#0dcaf0', '#ffc107', '#dc3545']
            )
        ])
        
        fig1.update_layout(
            title='Traffic Level Distribution',
            template='plotly_dark',
            height=400
        )
        
        # Hourly traffic pattern
        hourly_avg = sample_data.groupby('hour')['vehicle_count'].mean()
        
        fig2 = go.Figure()
        fig2.add_trace(go.Scatter(
            x=hourly_avg.index,
            y=hourly_avg.values,
            mode='lines+markers',
            name='Average Vehicle Count',
            line=dict(color='#0d6efd')
        ))
        
        fig2.update_layout(
            title='Average Traffic by Hour of Day',
            xaxis_title='Hour of Day',
            yaxis_title='Average Vehicle Count',
            template='plotly_dark',
            height=400
        )
        
        # Weekly traffic pattern
        weekly_avg = sample_data.groupby('day_of_week')['vehicle_count'].mean()
        day_names = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        
        fig3 = go.Figure()
        fig3.add_trace(go.Bar(
            x=day_names,
            y=weekly_avg.values,
            marker_color='#6f42c1'
        ))
        
        fig3.update_layout(
            title='Average Traffic by Day of Week',
            xaxis_title='Day of Week',
            yaxis_title='Average Vehicle Count',
            template='plotly_dark',
            height=400
        )
        
        distribution_chart = json.dumps(fig1, cls=plotly.utils.PlotlyJSONEncoder)
        hourly_chart = json.dumps(fig2, cls=plotly.utils.PlotlyJSONEncoder)
        weekly_chart = json.dumps(fig3, cls=plotly.utils.PlotlyJSONEncoder)
        
        # Get model metrics
        metrics = predictor.get_model_metrics()
        
        return render_template('analytics.html',
                             distribution_chart=distribution_chart,
                             hourly_chart=hourly_chart,
                             weekly_chart=weekly_chart,
                             metrics=metrics)
                             
    except Exception as e:
        logging.error(f"Analytics error: {str(e)}")
        flash('Error loading analytics data', 'error')
        return render_template('analytics.html')

@app.route('/api/retrain', methods=['POST'])
@login_required
def retrain_model():
    """API endpoint to retrain the model with new data"""
    try:
        # Generate fresh training data
        training_data = generate_sample_data(days=365)
        
        # Retrain the model
        accuracy = predictor.train_model(training_data)
        
        return jsonify({
            'success': True,
            'message': f'Model retrained successfully. New accuracy: {accuracy:.2f}%'
        })
        
    except Exception as e:
        logging.error(f"Model retraining error: {str(e)}")
        return jsonify({
            'success': False,
            'message': 'Error retraining model'
        }), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
