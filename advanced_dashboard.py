import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import json

print("=" * 60)
print("🏏 CREATING ADVANCED IPL DASHBOARD")
print("=" * 60)

# Load data
print("\nLoading data...")
matches = pd.read_csv("dataset/archive/matches.csv")
deliveries = pd.read_csv("dataset/archive/deliveries.csv")
print(f"✅ Loaded {len(matches)} matches and {len(deliveries)} deliveries")

# Get all unique teams
all_teams = sorted(list(set(matches['team1'].unique()) | set(matches['team2'].unique())))

# Team logos (using emoji/text for now - you can replace with actual logo URLs)
team_logos = {
    'Mumbai Indians': '🔵',
    'Chennai Super Kings': '🟡',
    'Royal Challengers Bangalore': '🔴',
    'Kolkata Knight Riders': '🟣',
    'Delhi Capitals': '🔵',
    'Sunrisers Hyderabad': '🟠',
    'Rajasthan Royals': '💙',
    'Kings XI Punjab': '🔴',
    'Delhi Daredevils': '🔵',
    'Deccan Chargers': '🔵',
    'Pune Warriors': '⚪',
    'Gujarat Lions': '🦁',
    'Rising Pune Supergiant': '🟣',
    'Rising Pune Supergiants': '🟣',
    'Kochi Tuskers Kerala': '🟡'
}

# Calculate team statistics
print("\nCalculating team statistics...")
team_stats = {}

for team in all_teams:
    team_matches = matches[(matches['team1'] == team) | (matches['team2'] == team)]
    wins = len(matches[matches['winner'] == team])
    losses = len(team_matches) - wins
    
    # Get players for this team
    team_deliveries = deliveries[
        (deliveries['batting_team'] == team) | (deliveries['bowling_team'] == team)
    ]
    
    batsmen = team_deliveries[team_deliveries['batting_team'] == team]['batsman'].unique()
    bowlers = team_deliveries[team_deliveries['bowling_team'] == team]['bowler'].unique()
    all_players = sorted(list(set(batsmen) | set(bowlers)))
    
    team_stats[team] = {
        'matches': len(team_matches),
        'wins': wins,
        'losses': losses,
        'win_percentage': round((wins / len(team_matches) * 100) if len(team_matches) > 0 else 0, 2),
        'players': all_players[:50]  # Limit to 50 players per team
    }

# Calculate player statistics
print("Calculating player statistics...")
player_stats = {}

for team in all_teams:
    team_deliveries = deliveries[deliveries['batting_team'] == team]
    
    for player in team_stats[team]['players']:
        player_deliveries = deliveries[deliveries['batsman'] == player]
        
        if len(player_deliveries) > 0:
            runs = player_deliveries['batsman_runs'].sum()
            balls = len(player_deliveries)
            fours = len(player_deliveries[player_deliveries['batsman_runs'] == 4])
            sixes = len(player_deliveries[player_deliveries['batsman_runs'] == 6])
            strike_rate = round((runs / balls * 100) if balls > 0 else 0, 2)
            
            # Bowling stats
            bowling_deliveries = deliveries[deliveries['bowler'] == player]
            wickets = len(bowling_deliveries[bowling_deliveries['player_dismissed'].notna()])
            runs_conceded = bowling_deliveries['total_runs'].sum()
            balls_bowled = len(bowling_deliveries)
            economy = round((runs_conceded / balls_bowled * 6) if balls_bowled > 0 else 0, 2)
            
            player_stats[player] = {
                'team': team,
                'runs': int(runs),
                'balls': balls,
                'fours': fours,
                'sixes': sixes,
                'strike_rate': strike_rate,
                'wickets': wickets,
                'economy': economy,
                'matches': len(player_deliveries['match_id'].unique())
            }

print("Generating HTML dashboard...")

# Create HTML
html_content = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>IPL Analytics Dashboard</title>
    <script src="https://cdn.plot.ly/plotly-latest.min.js"></script>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }}
        
        .container {{
            max-width: 1400px;
            margin: 0 auto;
            background: white;
            border-radius: 20px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            overflow: hidden;
        }}
        
        .header {{
            background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
            color: white;
            padding: 30px;
            text-align: center;
        }}
        
        .header h1 {{
            font-size: 2.5em;
            margin-bottom: 10px;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        }}
        
        .header p {{
            font-size: 1.1em;
            opacity: 0.9;
        }}
        
        .controls {{
            padding: 30px;
            background: #f8f9fa;
            border-bottom: 2px solid #e9ecef;
        }}
        
        .control-group {{
            margin-bottom: 20px;
        }}
        
        .control-group label {{
            display: block;
            font-weight: 600;
            margin-bottom: 8px;
            color: #495057;
            font-size: 1.1em;
        }}
        
        select {{
            width: 100%;
            padding: 12px 15px;
            font-size: 16px;
            border: 2px solid #dee2e6;
            border-radius: 8px;
            background: white;
            cursor: pointer;
            transition: all 0.3s;
        }}
        
        select:hover {{
            border-color: #667eea;
        }}
        
        select:focus {{
            outline: none;
            border-color: #667eea;
            box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
        }}
        
        .content {{
            padding: 30px;
        }}
        
        .stats-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }}
        
        .stat-card {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 25px;
            border-radius: 15px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            transition: transform 0.3s;
        }}
        
        .stat-card:hover {{
            transform: translateY(-5px);
        }}
        
        .stat-card h3 {{
            font-size: 0.9em;
            opacity: 0.9;
            margin-bottom: 10px;
            text-transform: uppercase;
            letter-spacing: 1px;
        }}
        
        .stat-card .value {{
            font-size: 2.5em;
            font-weight: bold;
        }}
        
        .table-container {{
            background: white;
            border-radius: 15px;
            padding: 25px;
            margin-bottom: 30px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        }}
        
        .table-container h2 {{
            color: #1e3c72;
            margin-bottom: 20px;
            font-size: 1.8em;
        }}
        
        table {{
            width: 100%;
            border-collapse: collapse;
        }}
        
        th {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 15px;
            text-align: left;
            font-weight: 600;
            text-transform: uppercase;
            font-size: 0.9em;
            letter-spacing: 1px;
        }}
        
        td {{
            padding: 12px 15px;
            border-bottom: 1px solid #e9ecef;
        }}
        
        tr:hover {{
            background: #f8f9fa;
        }}
        
        .player-row {{
            cursor: pointer;
            transition: all 0.2s;
        }}
        
        .player-row:hover {{
            background: #e7f3ff !important;
            transform: scale(1.01);
        }}
        
        .chart-container {{
            background: white;
            border-radius: 15px;
            padding: 25px;
            margin-bottom: 30px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        }}
        
        .hidden {{
            display: none;
        }}
        
        .team-logo {{
            font-size: 1.5em;
            margin-right: 10px;
        }}
        
        .badge {{
            display: inline-block;
            padding: 5px 12px;
            border-radius: 20px;
            font-size: 0.85em;
            font-weight: 600;
        }}
        
        .badge-success {{
            background: #d4edda;
            color: #155724;
        }}
        
        .badge-danger {{
            background: #f8d7da;
            color: #721c24;
        }}
        
        .loading {{
            text-align: center;
            padding: 50px;
            font-size: 1.2em;
            color: #6c757d;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🏏 IPL Analytics Dashboard</h1>
            <p>Comprehensive Team & Player Statistics (2008-2019)</p>
        </div>
        
        <div class="controls">
            <div class="control-group">
                <label for="teamSelect">Select Team:</label>
                <select id="teamSelect" onchange="updateTeamView()">
                    <option value="">-- Select a Team --</option>
                    {' '.join([f'<option value="{team}">{team_logos.get(team, "⚪")} {team}</option>' for team in all_teams])}
                </select>
            </div>
            
            <div class="control-group hidden" id="playerSelectGroup">
                <label for="playerSelect">Select Player:</label>
                <select id="playerSelect" onchange="updatePlayerView()">
                    <option value="">-- Select a Player --</option>
                </select>
            </div>
        </div>
        
        <div class="content">
            <div id="teamView" class="hidden">
                <div class="stats-grid" id="teamStats"></div>
                <div class="table-container">
                    <h2>Team Performance</h2>
                    <table id="teamTable"></table>
                </div>
                <div class="chart-container">
                    <div id="teamChart"></div>
                </div>
                <div class="table-container">
                    <h2>Team Players</h2>
                    <table id="playersTable"></table>
                </div>
            </div>
            
            <div id="playerView" class="hidden">
                <div class="stats-grid" id="playerStats"></div>
                <div class="chart-container">
                    <div id="playerChart"></div>
                </div>
            </div>
            
            <div id="welcomeView">
                <div class="loading">
                    <h2>👋 Welcome to IPL Analytics Dashboard</h2>
                    <p style="margin-top: 20px;">Select a team from the dropdown above to view detailed statistics</p>
                </div>
            </div>
        </div>
    </div>
    
    <script>
        const teamStats = {json.dumps(team_stats)};
        const playerStats = {json.dumps(player_stats)};
        const teamLogos = {json.dumps(team_logos)};
        
        function updateTeamView() {{
            const teamSelect = document.getElementById('teamSelect');
            const selectedTeam = teamSelect.value;
            
            if (!selectedTeam) {{
                document.getElementById('teamView').classList.add('hidden');
                document.getElementById('playerView').classList.add('hidden');
                document.getElementById('playerSelectGroup').classList.add('hidden');
                document.getElementById('welcomeView').classList.remove('hidden');
                return;
            }}
            
            document.getElementById('welcomeView').classList.add('hidden');
            document.getElementById('teamView').classList.remove('hidden');
            document.getElementById('playerView').classList.add('hidden');
            document.getElementById('playerSelectGroup').classList.remove('hidden');
            
            const stats = teamStats[selectedTeam];
            const logo = teamLogos[selectedTeam] || '⚪';
            
            // Update stats cards
            document.getElementById('teamStats').innerHTML = `
                <div class="stat-card">
                    <h3>Matches Played</h3>
                    <div class="value">${{stats.matches}}</div>
                </div>
                <div class="stat-card">
                    <h3>Wins</h3>
                    <div class="value">${{stats.wins}}</div>
                </div>
                <div class="stat-card">
                    <h3>Losses</h3>
                    <div class="value">${{stats.losses}}</div>
                </div>
                <div class="stat-card">
                    <h3>Win %</h3>
                    <div class="value">${{stats.win_percentage}}%</div>
                </div>
            `;
            
            // Update team table
            document.getElementById('teamTable').innerHTML = `
                <tr>
                    <th>Team</th>
                    <th>Matches</th>
                    <th>Wins</th>
                    <th>Losses</th>
                    <th>Win %</th>
                </tr>
                <tr>
                    <td><span class="team-logo">${{logo}}</span>${{selectedTeam}}</td>
                    <td>${{stats.matches}}</td>
                    <td><span class="badge badge-success">${{stats.wins}}</span></td>
                    <td><span class="badge badge-danger">${{stats.losses}}</span></td>
                    <td>${{stats.win_percentage}}%</td>
                </tr>
            `;
            
            // Update players dropdown
            const playerSelect = document.getElementById('playerSelect');
            playerSelect.innerHTML = '<option value="">-- Select a Player --</option>';
            stats.players.forEach(player => {{
                playerSelect.innerHTML += `<option value="${{player}}">${{player}}</option>`;
            }});
            
            // Update players table
            let playersTableHTML = `
                <tr>
                    <th>Player Name</th>
                    <th>Matches</th>
                    <th>Runs</th>
                    <th>Strike Rate</th>
                    <th>Wickets</th>
                </tr>
            `;
            
            stats.players.slice(0, 20).forEach(player => {{
                const pStats = playerStats[player];
                if (pStats) {{
                    playersTableHTML += `
                        <tr class="player-row" onclick="selectPlayer('${{player}}')">
                            <td><strong>${{player}}</strong></td>
                            <td>${{pStats.matches}}</td>
                            <td>${{pStats.runs}}</td>
                            <td>${{pStats.strike_rate}}</td>
                            <td>${{pStats.wickets}}</td>
                        </tr>
                    `;
                }}
            }});
            
            document.getElementById('playersTable').innerHTML = playersTableHTML;
            
            // Create team chart
            createTeamChart(selectedTeam, stats);
        }}
        
        function selectPlayer(playerName) {{
            document.getElementById('playerSelect').value = playerName;
            updatePlayerView();
        }}
        
        function updatePlayerView() {{
            const playerSelect = document.getElementById('playerSelect');
            const selectedPlayer = playerSelect.value;
            
            if (!selectedPlayer) {{
                document.getElementById('playerView').classList.add('hidden');
                return;
            }}
            
            document.getElementById('playerView').classList.remove('hidden');
            
            const stats = playerStats[selectedPlayer];
            
            // Update player stats cards
            document.getElementById('playerStats').innerHTML = `
                <div class="stat-card">
                    <h3>Matches</h3>
                    <div class="value">${{stats.matches}}</div>
                </div>
                <div class="stat-card">
                    <h3>Total Runs</h3>
                    <div class="value">${{stats.runs}}</div>
                </div>
                <div class="stat-card">
                    <h3>Strike Rate</h3>
                    <div class="value">${{stats.strike_rate}}</div>
                </div>
                <div class="stat-card">
                    <h3>Fours</h3>
                    <div class="value">${{stats.fours}}</div>
                </div>
                <div class="stat-card">
                    <h3>Sixes</h3>
                    <div class="value">${{stats.sixes}}</div>
                </div>
                <div class="stat-card">
                    <h3>Wickets</h3>
                    <div class="value">${{stats.wickets}}</div>
                </div>
                <div class="stat-card">
                    <h3>Economy</h3>
                    <div class="value">${{stats.economy}}</div>
                </div>
            `;
            
            // Create player chart
            createPlayerChart(selectedPlayer, stats);
            
            // Scroll to player view
            document.getElementById('playerView').scrollIntoView({{ behavior: 'smooth' }});
        }}
        
        function createTeamChart(teamName, stats) {{
            const data = [
                {{
                    x: ['Wins', 'Losses'],
                    y: [stats.wins, stats.losses],
                    type: 'bar',
                    marker: {{
                        color: ['#28a745', '#dc3545']
                    }},
                    text: [stats.wins, stats.losses],
                    textposition: 'outside'
                }}
            ];
            
            const layout = {{
                title: `${{teamName}} - Win/Loss Record`,
                xaxis: {{ title: 'Result' }},
                yaxis: {{ title: 'Count' }},
                height: 400
            }};
            
            Plotly.newPlot('teamChart', data, layout);
        }}
        
        function createPlayerChart(playerName, stats) {{
            const data = [
                {{
                    labels: ['Fours', 'Sixes', 'Other Runs'],
                    values: [stats.fours * 4, stats.sixes * 6, stats.runs - (stats.fours * 4 + stats.sixes * 6)],
                    type: 'pie',
                    marker: {{
                        colors: ['#17a2b8', '#ffc107', '#6c757d']
                    }}
                }}
            ];
            
            const layout = {{
                title: `${{playerName}} - Runs Breakdown`,
                height: 400
            }};
            
            Plotly.newPlot('playerChart', data, layout);
        }}
    </script>
</body>
</html>
"""

# Save HTML
output_file = 'IPL_Advanced_Dashboard.html'
with open(output_file, 'w', encoding='utf-8') as f:
    f.write(html_content)

print(f"\n✅ Advanced dashboard created: {output_file}")
print(f"📂 Location: {output_file}")
print(f"\n🌐 Opening in browser...")

# Open in browser
import webbrowser
import os
webbrowser.open('file://' + os.path.realpath(output_file))

print("\n" + "=" * 60)
print("✅ ADVANCED DASHBOARD READY!")
print("=" * 60)
print("\n📊 Features:")
print("   ✅ Team dropdown with logos")
print("   ✅ Team statistics cards")
print("   ✅ Win/Loss tables")
print("   ✅ Player lists per team")
print("   ✅ Individual player stats")
print("   ✅ Interactive charts")
print("   ✅ Beautiful modern UI")
print("\n" + "=" * 60)
