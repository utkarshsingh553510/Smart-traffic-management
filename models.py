# This file contains database models if needed in the future
# Currently the application uses in-memory processing
# but can be extended to store predictions and user data

from datetime import datetime

class TrafficPrediction:
    """Data model for traffic predictions"""
    def __init__(self, vehicle_count, hour, day_of_week, weather_condition, 
                 road_type, predicted_level, confidence, timestamp=None):
        self.vehicle_count = vehicle_count
        self.hour = hour
        self.day_of_week = day_of_week
        self.weather_condition = weather_condition
        self.road_type = road_type
        self.predicted_level = predicted_level
        self.confidence = confidence
        self.timestamp = timestamp or datetime.now()
    
    def to_dict(self):
        return {
            'vehicle_count': self.vehicle_count,
            'hour': self.hour,
            'day_of_week': self.day_of_week,
            'weather_condition': self.weather_condition,
            'road_type': self.road_type,
            'predicted_level': self.predicted_level,
            'confidence': self.confidence,
            'timestamp': self.timestamp.isoformat()
        }

class ModelMetrics:
    """Data model for ML model performance metrics"""
    def __init__(self, accuracy, precision, recall, f1_score, training_date=None):
        self.accuracy = accuracy
        self.precision = precision
        self.recall = recall
        self.f1_score = f1_score
        self.training_date = training_date or datetime.now()
    
    def to_dict(self):
        return {
            'accuracy': self.accuracy,
            'precision': self.precision,
            'recall': self.recall,
            'f1_score': self.f1_score,
            'training_date': self.training_date.isoformat()
        }
