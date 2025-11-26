import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, classification_report
from sklearn.preprocessing import StandardScaler
import joblib
import os
import logging
from datetime import datetime

class TrafficPredictor:
    """Machine Learning model for traffic level prediction using Random Forest"""
    
    def __init__(self):
        self.model = RandomForestClassifier(
            n_estimators=100,
            random_state=42,
            max_depth=10,
            min_samples_split=5,
            min_samples_leaf=2
        )
        self.scaler = StandardScaler()
        self.is_trained = False
        self.metrics = {}
        self.feature_names = ['vehicle_count', 'hour', 'day_of_week', 'weather_condition', 'road_type']
        
        # Try to load existing model
        self._load_model()
        
        # If no model exists, train with sample data
        if not self.is_trained:
            self._train_initial_model()
    
    def _load_model(self):
        """Load trained model from disk if available"""
        try:
            if os.path.exists('traffic_model.joblib') and os.path.exists('scaler.joblib'):
                self.model = joblib.load('traffic_model.joblib')
                self.scaler = joblib.load('scaler.joblib')
                
                if os.path.exists('model_metrics.joblib'):
                    self.metrics = joblib.load('model_metrics.joblib')
                
                self.is_trained = True
                logging.info("Loaded existing model from disk")
        except Exception as e:
            logging.warning(f"Could not load existing model: {str(e)}")
    
    def _save_model(self):
        """Save trained model to disk"""
        try:
            joblib.dump(self.model, 'traffic_model.joblib')
            joblib.dump(self.scaler, 'scaler.joblib')
            joblib.dump(self.metrics, 'model_metrics.joblib')
            logging.info("Model saved successfully")
        except Exception as e:
            logging.error(f"Error saving model: {str(e)}")
    
    def _train_initial_model(self):
        """Train initial model with generated sample data"""
        try:
            from data_generator import generate_sample_data
            
            # Generate training data
            training_data = generate_sample_data(days=365)
            self.train_model(training_data)
            logging.info("Initial model trained with sample data")
        except Exception as e:
            logging.error(f"Error training initial model: {str(e)}")
    
    def prepare_features(self, data):
        """Prepare features for training or prediction"""
        if isinstance(data, pd.DataFrame):
            features = data[self.feature_names].values
        else:
            features = np.array(data).reshape(1, -1) if len(np.array(data).shape) == 1 else np.array(data)
        
        return features
    
    def train_model(self, training_data):
        """Train the Random Forest model"""
        try:
            # Prepare features and target
            X = self.prepare_features(training_data)
            y = training_data['traffic_level'].values
            
            # Split data
            X_train, X_test, y_train, y_test = train_test_split(
                X, y, test_size=0.2, random_state=42, stratify=y
            )
            
            # Scale features
            X_train_scaled = self.scaler.fit_transform(X_train)
            X_test_scaled = self.scaler.transform(X_test)
            
            # Train model
            self.model.fit(X_train_scaled, y_train)
            
            # Make predictions for evaluation
            y_pred = self.model.predict(X_test_scaled)
            
            # Calculate metrics
            accuracy = accuracy_score(y_test, y_pred)
            precision = precision_score(y_test, y_pred, average='weighted')
            recall = recall_score(y_test, y_pred, average='weighted')
            f1 = f1_score(y_test, y_pred, average='weighted')
            
            # Store metrics
            self.metrics = {
                'accuracy': accuracy,
                'precision': precision,
                'recall': recall,
                'f1_score': f1,
                'training_date': datetime.now().isoformat(),
                'training_samples': len(X_train),
                'test_samples': len(X_test)
            }
            
            self.is_trained = True
            self._save_model()
            
            logging.info(f"Model trained successfully. Accuracy: {accuracy:.4f}")
            return accuracy * 100
            
        except Exception as e:
            logging.error(f"Error training model: {str(e)}")
            raise
    
    def predict_single(self, features):
        """Make a single prediction"""
        if not self.is_trained:
            raise ValueError("Model is not trained")
        
        try:
            # Prepare and scale features
            features_array = np.array(features).reshape(1, -1)
            features_scaled = self.scaler.transform(features_array)
            
            # Make prediction
            prediction = self.model.predict(features_scaled)[0]
            
            # Get prediction probabilities for confidence
            probabilities = self.model.predict_proba(features_scaled)[0]
            confidence = max(probabilities)
            
            return int(prediction), float(confidence)
            
        except Exception as e:
            logging.error(f"Error making single prediction: {str(e)}")
            raise
    
    def predict_batch(self, features_batch):
        """Make batch predictions"""
        if not self.is_trained:
            raise ValueError("Model is not trained")
        
        try:
            # Scale features
            features_scaled = self.scaler.transform(features_batch)
            
            # Make predictions
            predictions = self.model.predict(features_scaled)
            
            return predictions.astype(int)
            
        except Exception as e:
            logging.error(f"Error making batch predictions: {str(e)}")
            raise
    
    def get_feature_importance(self):
        """Get feature importance from the trained model"""
        if not self.is_trained:
            return None
        
        try:
            importance = self.model.feature_importances_
            feature_importance = dict(zip(self.feature_names, importance))
            return feature_importance
        except Exception as e:
            logging.error(f"Error getting feature importance: {str(e)}")
            return None
    
    def get_model_metrics(self):
        """Get current model performance metrics"""
        return self.metrics if self.is_trained else None
    
    def predict_with_explanation(self, features):
        """Make prediction with feature importance explanation"""
        prediction, confidence = self.predict_single(features)
        feature_importance = self.get_feature_importance()
        
        explanation = {
            'prediction': prediction,
            'confidence': confidence,
            'feature_values': dict(zip(self.feature_names, features)),
            'feature_importance': feature_importance
        }
        
        return explanation
