import pandas as pd
import numpy as np
from pymongo import MongoClient

# MongoDB connection
client = MongoClient('mongodb://localhost:27017/')
db = client['ipl_analytics']

def calculate_player_batting_stats(deliveries_csv_path):
    """Calculate batting statistics for all players"""
    
    # Read deliveries data
    deliveries = pd.read_csv(deliveries_csv_path)
    
    # Calculate runs per batsman
    runs = deliveries.groupby('batsman')['batsman_runs'].sum()
    
    # Calculate balls faced
    balls = deliveries.groupby('batsman').size()
    
    # Calculate fours
    fours = deliveries[deliveries['batsman_runs'] == 4].groupby('batsman').size()
    
    # Calculate sixes
    sixes = deliveries[deliveries['batsman_runs'] == 6].groupby('batsman').size()
    
    # Create stats dataframe
    stats = pd.DataFrame({
        'runs': runs,
        'balls': balls,
        'fours': fours,
        'sixes': sixes
    }).fillna(0)
    
    # Calculate strike rate
    stats['strike_rate'] = (stats['runs'] / stats['balls']) * 100
    
    # Calculate matches played
    matches = deliveries.groupby('batsman')['match_id'].nunique()
    stats['matches'] = matches
    
    # Calculate average (simplified - would need dismissals data)
    stats['average'] = stats['runs'] / stats['matches']
    
    return stats

def calculate_player_bowling_stats(deliveries_csv_path):
    """Calculate bowling statistics for all players"""
    
    deliveries = pd.read_csv(deliveries_csv_path)
    
    # Wickets taken
    wickets = deliveries[deliveries['is_wicket'] == 1].groupby('bowler').size()
    
    # Runs conceded
    runs_conceded = deliveries.groupby('bowler')['total_runs'].sum()
    
    # Balls bowled
    balls_bowled = deliveries.groupby('bowler').size()
    
    # Create bowling stats
    bowling_stats = pd.DataFrame({
        'wickets': wickets,
        'runs_conceded': runs_conceded,
        'balls_bowled': balls_bowled
    }).fillna(0)
    
    # Calculate economy rate
    bowling_stats['economy'] = (bowling_stats['runs_conceded'] / bowling_stats['balls_bowled']) * 6
    
    # Calculate average
    bowling_stats['bowling_average'] = bowling_stats['runs_conceded'] / bowling_stats['wickets']
    bowling_stats['bowling_average'] = bowling_stats['bowling_average'].replace([np.inf, -np.inf], 0)
    
    return bowling_stats

def save_to_mongodb(stats, collection_name):
    """Save statistics to MongoDB"""
    collection = db[collection_name]
    
    # Convert dataframe to dict and insert
    records = stats.reset_index().to_dict('records')
    
    # Clear existing data
    collection.delete_many({})
    
    # Insert new data
    if records:
        collection.insert_many(records)
        print(f"Inserted {len(records)} records into {collection_name}")

if __name__ == "__main__":
    # File paths
    deliveries_path = "../dataset/archive/deliveries.csv"
    
    print("Calculating player batting statistics...")
    batting_stats = calculate_player_batting_stats(deliveries_path)
    save_to_mongodb(batting_stats, 'player_batting_stats')
    
    print("Calculating player bowling statistics...")
    bowling_stats = calculate_player_bowling_stats(deliveries_path)
    save_to_mongodb(bowling_stats, 'player_bowling_stats')
    
    print("Player statistics calculation complete!")
