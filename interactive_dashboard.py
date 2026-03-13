import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import plotly.express as px

print("=" * 60)
print("🏏 CREATING INTERACTIVE IPL DASHBOARD")
print("=" * 60)

# Load data
print("\nLoading data...")
matches = pd.read_csv("dataset/archive/matches.csv")
deliveries = pd.read_csv("dataset/archive/deliveries.csv")
print(f"✅ Loaded {len(matches)} matches and {len(deliveries)} deliveries")

# Create subplots
fig = make_subplots(
    rows=3, cols=2,
    subplot_titles=(
        'Top 10 Run Scorers',
        'Win Distribution',
        'Matches by Season',
        'Top 10 Wicket Takers',
        'Runs by Match Phase',
        'Boundaries: 4s vs 6s'
    ),
    specs=[
        [{"type": "bar"}, {"type": "pie"}],
        [{"type": "scatter"}, {"type": "bar"}],
        [{"type": "bar"}, {"type": "bar"}]
    ],
    vertical_spacing=0.12,
    horizontal_spacing=0.1
)

# 1. Top Run Scorers
top_scorers = deliveries.groupby('batsman')['batsman_runs'].sum().sort_values(ascending=False).head(10)
fig.add_trace(
    go.Bar(
        y=top_scorers.index[::-1],
        x=top_scorers.values[::-1],
        orientation='h',
        marker_color='steelblue',
        text=top_scorers.values[::-1],
        textposition='outside',
        name='Runs'
    ),
    row=1, col=1
)

# 2. Win Distribution
wins = matches['winner'].value_counts().head(8)
fig.add_trace(
    go.Pie(
        labels=wins.index,
        values=wins.values,
        hole=0.3,
        name='Wins'
    ),
    row=1, col=2
)

# 3. Matches by Season
season_matches = matches.groupby('Season').size()
fig.add_trace(
    go.Scatter(
        x=season_matches.index,
        y=season_matches.values,
        mode='lines+markers',
        marker=dict(size=10, color='orange'),
        line=dict(width=3, color='orange'),
        name='Matches'
    ),
    row=2, col=1
)

# 4. Top Wicket Takers
wickets = deliveries[deliveries['player_dismissed'].notna()].groupby('bowler').size().sort_values(ascending=False).head(10)
fig.add_trace(
    go.Bar(
        y=wickets.index[::-1],
        x=wickets.values[::-1],
        orientation='h',
        marker_color='coral',
        text=wickets.values[::-1],
        textposition='outside',
        name='Wickets'
    ),
    row=2, col=2
)

# 5. Runs by Phase
deliveries['phase'] = deliveries['over'].apply(
    lambda x: 'Powerplay' if x <= 6 else ('Middle' if x <= 15 else 'Death')
)
phase_runs = deliveries.groupby('phase')['total_runs'].sum()
phase_order = ['Powerplay', 'Middle', 'Death']
phase_runs = phase_runs.reindex(phase_order)
colors_phase = ['#3498db', '#2ecc71', '#e74c3c']
fig.add_trace(
    go.Bar(
        x=phase_runs.index,
        y=phase_runs.values,
        marker_color=colors_phase,
        text=phase_runs.values,
        textposition='outside',
        name='Runs'
    ),
    row=3, col=1
)

# 6. Boundaries
fours = deliveries[deliveries['batsman_runs'] == 4].groupby('batsman').size().sort_values(ascending=False).head(10)
sixes = deliveries[deliveries['batsman_runs'] == 6].groupby('batsman').size().sort_values(ascending=False).head(10)
top_players = list(set(fours.index) | set(sixes.index))[:10]
fours_data = [fours.get(player, 0) for player in top_players]
sixes_data = [sixes.get(player, 0) for player in top_players]

fig.add_trace(
    go.Bar(
        y=top_players,
        x=fours_data,
        orientation='h',
        name='Fours',
        marker_color='skyblue'
    ),
    row=3, col=2
)
fig.add_trace(
    go.Bar(
        y=top_players,
        x=sixes_data,
        orientation='h',
        name='Sixes',
        marker_color='orange'
    ),
    row=3, col=2
)

# Update layout
fig.update_layout(
    title_text="<b>IPL Analytics Dashboard (2008-2019)</b>",
    title_font_size=24,
    title_x=0.5,
    showlegend=True,
    height=1200,
    template='plotly_white'
)

# Update axes
fig.update_xaxes(title_text="Total Runs", row=1, col=1)
fig.update_xaxes(title_text="Season", row=2, col=1)
fig.update_yaxes(title_text="Matches", row=2, col=1)
fig.update_xaxes(title_text="Total Wickets", row=2, col=2)
fig.update_xaxes(title_text="Total Runs", row=3, col=1)
fig.update_xaxes(title_text="Count", row=3, col=2)

# Save as HTML
output_file = 'IPL_Interactive_Dashboard.html'
fig.write_html(output_file)

print(f"\n✅ Interactive dashboard created: {output_file}")
print(f"📂 Location: {output_file}")
print(f"\n🌐 Opening in browser...")

# Open in browser
import webbrowser
import os
webbrowser.open('file://' + os.path.realpath(output_file))

print("\n" + "=" * 60)
print("✅ DASHBOARD READY!")
print("=" * 60)
print("\n📊 Key Statistics:")
print(f"   Total Matches: {len(matches)}")
print(f"   Total Deliveries: {len(deliveries)}")
print(f"   Top Scorer: {top_scorers.index[0]} ({int(top_scorers.values[0])} runs)")
print(f"   Top Wicket Taker: {wickets.index[0]} ({int(wickets.values[0])} wickets)")
print(f"   Most Wins: {wins.index[0]} ({wins.values[0]} wins)")
print("\n" + "=" * 60)
