import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

def generate_sample_data(days=30, records_per_day=48):
    """
    Generate realistic sample traffic data for training and demonstration
    
    Args:
        days: Number of days of data to generate
        records_per_day: Number of records per day (default 48 = every 30 minutes)
    
    Returns:
        pandas.DataFrame: Generated traffic data
    """
    
    # Set random seed for reproducibility
    np.random.seed(42)
    random.seed(42)
    
    data = []
    start_date = datetime.now() - timedelta(days=days)
    
    for day in range(days):
        current_date = start_date + timedelta(days=day)
        day_of_week = current_date.weekday()  # 0=Monday, 6=Sunday
        
        for record in range(records_per_day):
            # Calculate hour and minute based on record number
            total_minutes = (record * 24 * 60) // records_per_day
            hour = total_minutes // 60
            minute = total_minutes % 60
            
            timestamp = current_date.replace(hour=hour, minute=minute, second=0, microsecond=0)
            
            # Generate realistic traffic patterns
            vehicle_count = generate_vehicle_count(hour, day_of_week)
            
            # Weather condition (0=Clear, 1=Rain, 2=Snow, 3=Fog)
            weather_condition = generate_weather_condition()
            
            # Road type (0=Highway, 1=Arterial, 2=Local, 3=Residential)
            road_type = np.random.choice([0, 1, 2, 3], p=[0.2, 0.3, 0.3, 0.2])
            
            # Adjust vehicle count based on weather and road type
            vehicle_count = adjust_for_weather_and_road(vehicle_count, weather_condition, road_type)
            
            # Determine traffic level based on vehicle count
            traffic_level = determine_traffic_level(vehicle_count, hour, day_of_week)
            
            data.append({
                'timestamp': timestamp,
                'vehicle_count': vehicle_count,
                'hour': hour,
                'day_of_week': day_of_week,
                'weather_condition': weather_condition,
                'road_type': road_type,
                'traffic_level': traffic_level
            })
    
    return pd.DataFrame(data)

def generate_vehicle_count(hour, day_of_week):
    """Generate realistic vehicle count based on hour and day of week"""
    
    # Base traffic patterns by hour (peak hours: 7-9 AM, 5-7 PM)
    hourly_multiplier = {
        0: 0.1, 1: 0.05, 2: 0.05, 3: 0.05, 4: 0.1, 5: 0.2,
        6: 0.4, 7: 0.8, 8: 1.0, 9: 0.7, 10: 0.6, 11: 0.7,
        12: 0.8, 13: 0.7, 14: 0.6, 15: 0.7, 16: 0.8, 17: 1.0,
        18: 0.9, 19: 0.7, 20: 0.5, 21: 0.4, 22: 0.3, 23: 0.2
    }
    
    # Day of week multiplier (Monday=0, Sunday=6)
    # Weekdays have higher traffic than weekends
    daily_multiplier = {
        0: 1.0,  # Monday
        1: 1.0,  # Tuesday
        2: 1.0,  # Wednesday
        3: 1.0,  # Thursday
        4: 1.1,  # Friday (slightly higher)
        5: 0.8,  # Saturday
        6: 0.7   # Sunday
    }
    
    # Base vehicle count (vehicles per hour)
    base_count = 150
    
    # Apply multipliers with some random variation
    multiplier = hourly_multiplier[hour] * daily_multiplier[day_of_week]
    vehicle_count = base_count * multiplier
    
    # Add random variation (±20%)
    variation = np.random.uniform(0.8, 1.2)
    vehicle_count = int(vehicle_count * variation)
    
    # Ensure minimum count
    return max(vehicle_count, 1)

def generate_weather_condition():
    """Generate weather condition with realistic probabilities"""
    # 0=Clear (70%), 1=Rain (20%), 2=Snow (5%), 3=Fog (5%)
    return np.random.choice([0, 1, 2, 3], p=[0.70, 0.20, 0.05, 0.05])

def adjust_for_weather_and_road(vehicle_count, weather_condition, road_type):
    """Adjust vehicle count based on weather and road type"""
    
    # Weather impact on traffic
    weather_multiplier = {
        0: 1.0,   # Clear
        1: 0.8,   # Rain (reduces traffic)
        2: 0.6,   # Snow (significantly reduces traffic)
        3: 0.7    # Fog (reduces traffic)
    }
    
    # Road type capacity multiplier
    road_multiplier = {
        0: 2.0,   # Highway (high capacity)
        1: 1.5,   # Arterial (medium capacity)
        2: 1.0,   # Local (normal capacity)
        3: 0.5    # Residential (low capacity)
    }
    
    adjusted_count = vehicle_count * weather_multiplier[weather_condition] * road_multiplier[road_type]
    return int(max(adjusted_count, 1))

def determine_traffic_level(vehicle_count, hour, day_of_week):
    """Determine traffic level based on vehicle count and contextual factors"""
    
    # Base thresholds
    base_thresholds = {
        'low': 50,
        'normal': 150,
        'high': 250
    }
    
    # Adjust thresholds based on time and day
    # Peak hours have higher thresholds
    if hour in [7, 8, 17, 18]:  # Peak hours
        threshold_multiplier = 1.3
    elif hour in [6, 9, 16, 19]:  # Near-peak hours
        threshold_multiplier = 1.1
    else:
        threshold_multiplier = 1.0
    
    # Weekend thresholds are generally lower
    if day_of_week in [5, 6]:  # Weekend
        threshold_multiplier *= 0.8
    
    # Apply multiplier to thresholds
    low_threshold = base_thresholds['low'] * threshold_multiplier
    normal_threshold = base_thresholds['normal'] * threshold_multiplier
    high_threshold = base_thresholds['high'] * threshold_multiplier
    
    # Determine traffic level
    if vehicle_count <= low_threshold:
        return 0  # Low
    elif vehicle_count <= normal_threshold:
        return 1  # Normal
    elif vehicle_count <= high_threshold:
        return 2  # High
    else:
        return 3  # Heavy

def generate_csv_sample(filename='sample_traffic_data.csv', records=100):
    """Generate a sample CSV file for batch upload testing"""
    
    data = []
    for _ in range(records):
        vehicle_count = np.random.randint(10, 400)
        hour = np.random.randint(0, 24)
        day_of_week = np.random.randint(0, 7)
        weather_condition = np.random.choice([0, 1, 2, 3], p=[0.70, 0.20, 0.05, 0.05])
        road_type = np.random.choice([0, 1, 2, 3], p=[0.2, 0.3, 0.3, 0.2])
        
        data.append({
            'vehicle_count': vehicle_count,
            'hour': hour,
            'day_of_week': day_of_week,
            'weather_condition': weather_condition,
            'road_type': road_type
        })
    
    df = pd.DataFrame(data)
    df.to_csv(filename, index=False)
    return filename

if __name__ == '__main__':
    # Generate sample data for testing
    sample_data = generate_sample_data(days=7)
    print("Sample data generated:")
    print(sample_data.head())
    print(f"\nTraffic level distribution:")
    print(sample_data['traffic_level'].value_counts().sort_index())
    
    # Generate sample CSV
    csv_file = generate_csv_sample()
    print(f"\nSample CSV file generated: {csv_file}")
