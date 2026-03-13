import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime

# Set style
plt.style.use('seaborn-v0_8-darkgrid')
sns.set_palette("husl")

print("=" * 60)
print("🏏 IPL DATA ANALYTICS DASHBOARD")
print("=" * 60)
print("\nLoading data...")

# Load data
matches = pd.read_csv("dataset/archive/matches.csv")
deliveries = pd.read_csv("dataset/archive/deliveries.csv")

print(f"✅ Loaded {len(matches)} matches")
print(f"✅ Loaded {len(deliveries)} deliveries")
print("\nGenerating analytics...\n")

# Create figure with subplots
fig = plt.figure(figsize=(20, 12))
fig.suptitle('IPL Analytics Dashboard (2008-2019)', fontsize=24, fontweight='bold')

# 1. Top 10 Run Scorers
ax1 = plt.subplot(2, 3, 1)
top_scorers = deliveries.groupby('batsman')['batsman_runs'].sum().sort_values(ascending=False).head(10)
top_scorers.plot(kind='barh', ax=ax1, color='steelblue')
ax1.set_title('Top 10 Run Scorers', fontsize=14, fontweight='bold')
ax1.set_xlabel('Total Runs')
ax1.set_ylabel('Player')
for i, v in enumerate(top_scorers.values):
    ax1.text(v + 100, i, str(int(v)), va='center')

# 2. Wins by Team
ax2 = plt.subplot(2, 3, 2)
wins = matches['winner'].value_counts().head(8)
colors = plt.cm.Set3(range(len(wins)))
ax2.pie(wins.values, labels=wins.index, autopct='%1.1f%%', startangle=90, colors=colors)
ax2.set_title('Win Distribution (Top 8 Teams)', fontsize=14, fontweight='bold')

# 3. Matches by Season
ax3 = plt.subplot(2, 3, 3)
season_matches = matches.groupby('Season').size()
ax3.plot(range(len(season_matches)), season_matches.values, marker='o', linewidth=2, markersize=8)
ax3.set_title('Matches Played by Season', fontsize=14, fontweight='bold')
ax3.set_xlabel('Season')
ax3.set_ylabel('Number of Matches')
ax3.set_xticks(range(len(season_matches)))
ax3.set_xticklabels(season_matches.index, rotation=45)
ax3.grid(True, alpha=0.3)

# 4. Top 10 Wicket Takers
ax4 = plt.subplot(2, 3, 4)
wickets = deliveries[deliveries['player_dismissed'].notna()].groupby('bowler').size().sort_values(ascending=False).head(10)
wickets.plot(kind='barh', ax=ax4, color='coral')
ax4.set_title('Top 10 Wicket Takers', fontsize=14, fontweight='bold')
ax4.set_xlabel('Total Wickets')
ax4.set_ylabel('Bowler')
for i, v in enumerate(wickets.values):
    ax4.text(v + 2, i, str(int(v)), va='center')

# 5. Runs by Phase
ax5 = plt.subplot(2, 3, 5)
deliveries['phase'] = deliveries['over'].apply(
    lambda x: 'Powerplay (1-6)' if x <= 6 else ('Middle (7-15)' if x <= 15 else 'Death (16-20)')
)
phase_runs = deliveries.groupby('phase')['total_runs'].sum()
phase_order = ['Powerplay (1-6)', 'Middle (7-15)', 'Death (16-20)']
phase_runs = phase_runs.reindex(phase_order)
bars = ax5.bar(range(len(phase_runs)), phase_runs.values, color=['#3498db', '#2ecc71', '#e74c3c'])
ax5.set_title('Total Runs by Match Phase', fontsize=14, fontweight='bold')
ax5.set_xlabel('Match Phase')
ax5.set_ylabel('Total Runs')
ax5.set_xticks(range(len(phase_runs)))
ax5.set_xticklabels(phase_runs.index, rotation=15)
for i, v in enumerate(phase_runs.values):
    ax5.text(i, v + 5000, f'{int(v):,}', ha='center', fontweight='bold')

# 6. Boundaries Analysis
ax6 = plt.subplot(2, 3, 6)
fours = deliveries[deliveries['batsman_runs'] == 4].groupby('batsman').size().sort_values(ascending=False).head(10)
sixes = deliveries[deliveries['batsman_runs'] == 6].groupby('batsman').size().sort_values(ascending=False).head(10)
top_boundary_hitters = list(set(fours.index) | set(sixes.index))[:10]
fours_data = [fours.get(player, 0) for player in top_boundary_hitters]
sixes_data = [sixes.get(player, 0) for player in top_boundary_hitters]
x = range(len(top_boundary_hitters))
width = 0.35
ax6.barh([i - width/2 for i in x], fours_data, width, label='Fours', color='skyblue')
ax6.barh([i + width/2 for i in x], sixes_data, width, label='Sixes', color='orange')
ax6.set_yticks(x)
ax6.set_yticklabels(top_boundary_hitters)
ax6.set_xlabel('Count')
ax6.set_title('Top Boundary Hitters (4s vs 6s)', fontsize=14, fontweight='bold')
ax6.legend()

plt.tight_layout()

# Save the dashboard
output_file = 'IPL_Analytics_Dashboard.png'
plt.savefig(output_file, dpi=300, bbox_inches='tight')
print(f"✅ Dashboard saved as: {output_file}")

# Show the dashboard
plt.show()

# Print key statistics
print("\n" + "=" * 60)
print("📊 KEY STATISTICS")
print("=" * 60)

print(f"\n🏆 Total Matches: {len(matches)}")
print(f"🏏 Total Deliveries: {len(deliveries)}")
print(f"👥 Unique Players (Batsmen): {deliveries['batsman'].nunique()}")
print(f"🎯 Unique Players (Bowlers): {deliveries['bowler'].nunique()}")

print("\n🏆 TOP 5 TEAMS BY WINS:")
for i, (team, wins) in enumerate(matches['winner'].value_counts().head(5).items(), 1):
    print(f"  {i}. {team}: {wins} wins")

print("\n🏏 TOP 5 RUN SCORERS:")
for i, (player, runs) in enumerate(top_scorers.head(5).items(), 1):
    print(f"  {i}. {player}: {int(runs)} runs")

print("\n🎯 TOP 5 WICKET TAKERS:")
for i, (bowler, wickets_count) in enumerate(wickets.head(5).items(), 1):
    print(f"  {i}. {bowler}: {int(wickets_count)} wickets")

total_boundaries = len(deliveries[deliveries['batsman_runs'].isin([4, 6])])
print(f"\n💥 Total Boundaries: {total_boundaries}")
print(f"   - Fours: {len(deliveries[deliveries['batsman_runs'] == 4])}")
print(f"   - Sixes: {len(deliveries[deliveries['batsman_runs'] == 6])}")

print("\n" + "=" * 60)
print("✅ Analysis Complete!")
print("=" * 60)
