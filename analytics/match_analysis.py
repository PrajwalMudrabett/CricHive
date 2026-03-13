import pandas as pd
import numpy as np
from pymongo import MongoClient

# MongoDB connection
client = MongoClient('mongodb://localhost:27017/')
db = client['ipl_analytics']

def analyze_match_boundaries(deliveries_csv_path):
    """Analyze boundary patterns in matches"""
    
    deliveries = pd.read_csv(deliveries_csv_path)
    
    # Boundaries per match
    boundaries = deliveries[deliveries['batsman_runs'].isin([4, 6])]
    
    match_boundaries = boundaries.groupby('match_id').agg({
        'batsman_runs': ['count', 'sum']
    }).reset_index()
    
    match_boundaries.columns = ['match_id', 'boundary_count', 'boundary_runs']
    
    return match_boundaries

def analyze_wicket_distribution(deliveries_csv_path):
    """Analyze wicket distribution across overs"""
    
    deliveries = pd.read_csv(deliveries_csv_path)
    
    wickets = deliveries[deliveries['is_wicket'] == 1]
    
    # Wickets by over
    wickets_by_over = wickets.groupby('over').size().reset_index(name='wicket_count')
    
    # Wickets by dismissal kind
    wickets_by_kind = wickets.groupby('dismissal_kind').size().reset_index(name='count')
    
    return wickets_by_over, wickets_by_kind

def analyze_run_rate_phases(deliveries_csv_path):
    """Analyze run rate in different match phases"""
    
    deliveries = pd.read_csv(deliveries_csv_path)
    
    # Powerplay (overs 1-6)
    powerplay = deliveries[deliveries['over'] <= 6]
    powerplay_rr = (powerplay['total_runs'].sum() / len(powerplay)) * 6
    
    # Middle overs (7-15)
    middle = deliveries[(deliveries['over'] > 6) & (deliveries['over'] <= 15)]
    middle_rr = (middle['total_runs'].sum() / len(middle)) * 6
    
    # Death overs (16-20)
    death = deliveries[deliveries['over'] > 15]
    death_rr = (death['total_runs'].sum() / len(death)) * 6
    
    return {
        'powerplay_run_rate': round(powerplay_rr, 2),
        'middle_overs_run_rate': round(middle_rr, 2),
        'death_overs_run_rate': round(death_rr, 2)
    }

def save_to_mongodb(data, collection_name):
    """Save analysis to MongoDB"""
    collection = db[collection_name]
    
    # Clear existing data
    collection.delete_many({})
    
    # Insert new data
    if isinstance(data, pd.DataFrame):
        records = data.to_dict('records')
        if records:
            collection.insert_many(records)
    else:
        collection.insert_one(data)
    
    print(f"Saved data to {collection_name}")

if __name__ == "__main__":
    # File paths
    deliveries_path = "../dataset/archive/deliveries.csv"
    
    print("Analyzing match boundaries...")
    boundaries = analyze_match_boundaries(deliveries_path)
    save_to_mongodb(boundaries, 'match_boundaries')
    
    print("Analyzing wicket distribution...")
    wickets_over, wickets_kind = analyze_wicket_distribution(deliveries_path)
    save_to_mongodb(wickets_over, 'wickets_by_over')
    save_to_mongodb(wickets_kind, 'wickets_by_dismissal')
    
    print("Analyzing run rate phases...")
    run_rates = analyze_run_rate_phases(deliveries_path)
    save_to_mongodb(run_rates, 'run_rate_analysis')
    
    print("Match analysis complete!")
