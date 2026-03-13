import pandas as pd
from pymongo import MongoClient

# MongoDB connection
client = MongoClient('mongodb://localhost:27017/')
db = client['ipl_analytics']

def calculate_team_stats(matches_csv_path):
    """Calculate team statistics from matches data"""
    
    # Read matches data
    matches = pd.read_csv(matches_csv_path)
    
    team_stats = {}
    
    # Get unique teams
    teams = set(matches['team1'].unique()) | set(matches['team2'].unique())
    
    for team in teams:
        # Matches played
        team_matches = matches[(matches['team1'] == team) | (matches['team2'] == team)]
        matches_played = len(team_matches)
        
        # Wins
        wins = len(team_matches[team_matches['winner'] == team])
        
        # Losses
        losses = matches_played - wins
        
        # Win percentage
        win_percentage = (wins / matches_played * 100) if matches_played > 0 else 0
        
        # Titles won (finals won)
        titles = 0  # Would need to identify final matches
        
        team_stats[team] = {
            'team_name': team,
            'matches_played': matches_played,
            'wins': wins,
            'losses': losses,
            'win_percentage': round(win_percentage, 2),
            'titles_won': titles
        }
    
    return pd.DataFrame(team_stats.values())

def calculate_season_performance(matches_csv_path):
    """Calculate team performance by season"""
    
    matches = pd.read_csv(matches_csv_path)
    
    season_stats = matches.groupby(['season', 'winner']).size().reset_index(name='wins')
    
    return season_stats

def save_to_mongodb(stats, collection_name):
    """Save statistics to MongoDB"""
    collection = db[collection_name]
    
    # Convert dataframe to dict and insert
    records = stats.to_dict('records')
    
    # Clear existing data
    collection.delete_many({})
    
    # Insert new data
    if records:
        collection.insert_many(records)
        print(f"Inserted {len(records)} records into {collection_name}")

if __name__ == "__main__":
    # File paths
    matches_path = "../dataset/archive/matches.csv"
    
    print("Calculating team statistics...")
    team_stats = calculate_team_stats(matches_path)
    save_to_mongodb(team_stats, 'team_stats')
    
    print("Calculating season performance...")
    season_performance = calculate_season_performance(matches_path)
    save_to_mongodb(season_performance, 'season_performance')
    
    print("Team statistics calculation complete!")
