# Overview

Smart Traffic Management System is a Flask-based web application that uses machine learning to predict traffic levels and analyze traffic patterns. The system employs a Random Forest classifier to predict traffic congestion levels (Low, Normal, High, Heavy) based on various factors including vehicle count, time of day, weather conditions, and road type. The application provides an intuitive dashboard for real-time predictions, batch processing capabilities, and comprehensive analytics with interactive visualizations.

**NEW:** The system now includes a beautiful, secure authentication system with a modern login page and user session management.

# User Preferences

Preferred communication style: Simple, everyday language.

# System Architecture

## Frontend Architecture
- **Framework**: Flask with Jinja2 templating engine
- **UI Framework**: Bootstrap 5 with dark theme for responsive design
- **Visualization**: Plotly.js for interactive charts and graphs
- **Icons**: Font Awesome for consistent iconography
- **JavaScript**: Vanilla JS for form validation, loading states, and UI interactions
- **Authentication UI**: Beautiful gradient login page with floating animations and demo credentials

## Backend Architecture
- **Web Framework**: Flask with ProxyFix middleware for deployment compatibility
- **Authentication**: Flask-Login for secure user session management
- **Security**: Werkzeug password hashing with bcrypt-style security
- **ML Framework**: scikit-learn with Random Forest classifier for traffic prediction
- **Data Processing**: pandas and numpy for data manipulation and analysis
- **Model Persistence**: joblib for saving/loading trained models and scalers
- **Logging**: Python's built-in logging module for debugging and monitoring

## Data Management
- **Data Generation**: Custom synthetic data generator for training and demonstration
- **Model Storage**: File-based persistence using joblib (traffic_model.joblib, scaler.joblib, model_metrics.joblib)
- **Data Models**: Python classes for TrafficPrediction and ModelMetrics (prepared for future database integration)
- **Feature Engineering**: Standardization using sklearn's StandardScaler

## ML Model Design
- **Algorithm**: Random Forest Classifier with 100 estimators
- **Features**: Vehicle count, hour of day, day of week, weather condition, road type
- **Target**: Traffic level classification (0=Low, 1=Normal, 2=High, 3=Heavy)
- **Preprocessing**: Feature scaling and synthetic data generation with realistic traffic patterns
- **Model Evaluation**: Comprehensive metrics including accuracy, precision, recall, and F1-score

## Application Structure
- **Authentication System**: Login/logout routes with session management and user protection
- **Route Handlers**: Separate endpoints for dashboard, prediction, batch upload, and analytics (all protected)
- **Data Flow**: Login → Request → Feature preprocessing → Model prediction → Response formatting
- **Error Handling**: Try-catch blocks with fallback mechanisms and user-friendly error messages
- **State Management**: Session-based flash messaging for user feedback and login persistence
- **Demo Users**: Pre-configured test accounts (admin/traffic123, demo/demo123, manager/manager456)

# External Dependencies

## Python Libraries
- **Flask**: Web framework for HTTP handling and templating
- **Flask-Login**: User session management and authentication
- **Werkzeug**: WSGI utilities, middleware, and password hashing
- **scikit-learn**: Machine learning algorithms and preprocessing utilities
- **pandas**: Data manipulation and analysis
- **numpy**: Numerical computing and array operations
- **plotly**: Interactive data visualization and charting
- **joblib**: Model serialization and parallel processing

## Frontend Dependencies
- **Bootstrap 5**: CSS framework delivered via CDN (cdn.replit.com)
- **Font Awesome 6.4.0**: Icon library via CDN (cdnjs.cloudflare.com)
- **Plotly.js**: JavaScript charting library via CDN (cdn.plot.ly)

## Development Dependencies
- **Python Logging**: Built-in logging for debugging and monitoring
- **OS Environment Variables**: Configuration management for secrets and settings

## Future Integration Points
- **Database**: Prepared data models suggest future integration with SQL databases
- **File Upload**: CSV batch processing capability for external data integration
- **Model Retraining**: Infrastructure for continuous learning from new data