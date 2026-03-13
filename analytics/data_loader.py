import pandas as pd
import json

def load_and_preview_data():
    """Load CSV files and show preview"""
    
    print("=" * 60)
    print("IPL DATA LOADER - Preview")
    print("=" * 60)
    
    # Load matches data
    print("\n1. Loading matches.csv...")
    matches = pd.read_csv("../dataset/archive/matches.csv")
    print(f"   Total matches: {len(matches)}")
    print(f"   Columns: {list(matches.columns)}")
    print(f"   Seasons: {sorted(matches['Season'].unique())}")
    print("\n   Sample data:")
    print(matches.head(3))
    
    # Load deliveries data
    print("\n2. Loading deliveries.csv...")
    deliveries = pd.read_csv("../dataset/archive/deliveries.csv")
    print(f"   Total deliveries: {len(deliveries)}")
    print(f"   Columns: {list(deliveries.columns)}")
    print("\n   Sample data:")
    print(deliveries.head(3))
    
    # Basic statistics
    print("\n" + "=" * 60)
    print("QUICK STATISTICS")
    print("=" * 60)
    
    print(f"\nTotal Matches: {len(matches)}")
    print(f"Total Deliveries: {len(deliveries)}")
    print(f"Unique Teams: {len(set(matches['team1'].unique()) | set(matches['team2'].unique()))}")
    print(f"Unique Players (Batsmen): {deliveries['batsman'].nunique()}")
    print(f"Unique Players (Bowlers): {deliveries['bowler'].nunique()}")
    
    # Top teams
    print("\nTop 5 Teams by Wins:")
    top_teams = matches['winner'].value_counts().head(5)
    for team, wins in top_teams.items():
        print(f"  {team}: {wins} wins")
    
    # Top run scorers
    print("\nTop 5 Run Scorers:")
    top_scorers = deliveries.groupby('batsman')['batsman_runs'].sum().sort_values(ascending=False).head(5)
    for player, runs in top_scorers.items():
        print(f"  {player}: {runs} runs")
    
    return matches, deliveries

if __name__ == "__main__":
    try:
        matches, deliveries = load_and_preview_data()
        print("\n" + "=" * 60)
        print("Data loaded successfully!")
        print("=" * 60)
    except Exception as e:
        print(f"\nError loading data: {e}")
