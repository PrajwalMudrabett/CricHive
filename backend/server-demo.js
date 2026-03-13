const express = require('express');
const cors = require('cors');
const fs = require('fs');
const path = require('path');

const app = express();

// Middleware
app.use(cors());
app.use(express.json());

// Load CSV data (simplified for demo)
console.log('Starting IPL Analytics API in DEMO MODE (No MongoDB required)');
console.log('Loading data from CSV files...');

// Sample data for demo
const sampleTeams = [
  { team_id: 1, team_name: "Mumbai Indians", short_name: "MI", titles_won: 5 },
  { team_id: 2, team_name: "Chennai Super Kings", short_name: "CSK", titles_won: 5 },
  { team_id: 3, team_name: "Kolkata Knight Riders", short_name: "KKR", titles_won: 2 },
  { team_id: 4, team_name: "Royal Challengers Bangalore", short_name: "RCB", titles_won: 0 },
  { team_id: 5, team_name: "Sunrisers Hyderabad", short_name: "SRH", titles_won: 1 }
];

const samplePlayers = [
  { player_id: 1, name: "V Kohli", role: "Batsman", country: "India", batting_style: "Right-hand bat" },
  { player_id: 2, name: "SK Raina", role: "All-rounder", country: "India", batting_style: "Left-hand bat" },
  { player_id: 3, name: "RG Sharma", role: "Batsman", country: "India", batting_style: "Right-hand bat" },
  { player_id: 4, name: "MS Dhoni", role: "Wicket-keeper", country: "India", batting_style: "Right-hand bat" },
  { player_id: 5, name: "AB de Villiers", role: "Batsman", country: "South Africa", batting_style: "Right-hand bat" }
];

const sampleMatches = [
  { match_id: 1, season: 2019, team1: "Mumbai Indians", team2: "Chennai Super Kings", winner: "Mumbai Indians", venue: "Wankhede Stadium" },
  { match_id: 2, season: 2019, team1: "Royal Challengers Bangalore", team2: "Kolkata Knight Riders", winner: "Kolkata Knight Riders", venue: "M. Chinnaswamy Stadium" }
];

// Routes
app.get('/api/health', (req, res) => {
  res.json({ 
    status: 'OK', 
    message: 'IPL Analytics API is running in DEMO MODE',
    note: 'Install MongoDB for full functionality'
  });
});

// Teams routes
app.get('/api/teams', (req, res) => {
  res.json(sampleTeams);
});

app.get('/api/teams/:teamId', (req, res) => {
  const team = sampleTeams.find(t => t.team_id === parseInt(req.params.teamId));
  if (!team) {
    return res.status(404).json({ error: 'Team not found' });
  }
  res.json({
    ...team,
    home_venue: "Home Stadium",
    captain_history: ["Captain Name"]
  });
});

app.get('/api/teams/:teamId/stats', (req, res) => {
  res.json({
    matches_played: 200,
    wins: 120,
    losses: 80,
    win_percentage: 60.0,
    highest_score: 235
  });
});

// Players routes
app.get('/api/players', (req, res) => {
  const page = parseInt(req.query.page) || 1;
  const limit = parseInt(req.query.limit) || 20;
  
  res.json({
    players: samplePlayers,
    page,
    totalPages: 1,
    total: samplePlayers.length
  });
});

app.get('/api/players/:playerId', (req, res) => {
  const player = samplePlayers.find(p => p.player_id === parseInt(req.params.playerId));
  if (!player) {
    return res.status(404).json({ error: 'Player not found' });
  }
  res.json(player);
});

app.get('/api/players/:playerId/stats', (req, res) => {
  res.json({
    matches: 150,
    runs: 5000,
    average: 35.5,
    strike_rate: 130.5,
    fours: 450,
    sixes: 180,
    highest_score: 113
  });
});

// Matches routes
app.get('/api/matches', (req, res) => {
  res.json(sampleMatches);
});

app.get('/api/matches/:matchId', (req, res) => {
  const match = sampleMatches.find(m => m.match_id === parseInt(req.params.matchId));
  if (!match) {
    return res.status(404).json({ error: 'Match not found' });
  }
  res.json({
    ...match,
    toss_winner: match.team1,
    toss_decision: "bat",
    player_of_match: "Player Name"
  });
});

app.get('/api/matches/:matchId/deliveries', (req, res) => {
  res.json([
    { over: 1, ball: 1, batsman: "V Kohli", bowler: "J Bumrah", runs: 4 },
    { over: 1, ball: 2, batsman: "V Kohli", bowler: "J Bumrah", runs: 0 }
  ]);
});

// Analytics routes
app.get('/api/analytics/boundaries', (req, res) => {
  res.json({
    player: req.query.player || 'All Players',
    fours: 650,
    sixes: 220,
    total_boundaries: 870
  });
});

app.get('/api/analytics/wickets', (req, res) => {
  res.json([
    { bowler: "Lasith Malinga", wickets: 170 },
    { bowler: "Amit Mishra", wickets: 166 },
    { bowler: "Piyush Chawla", wickets: 157 }
  ]);
});

app.get('/api/analytics/runrate', (req, res) => {
  res.json({
    powerplay_runrate: 8.2,
    middle_overs_runrate: 7.5,
    death_overs_runrate: 10.1
  });
});

// Compare routes
app.get('/api/compare/players', (req, res) => {
  const { player1, player2 } = req.query;
  
  res.json({
    player1: {
      name: player1 || "V Kohli",
      runs: 5434,
      strike_rate: 130.5
    },
    player2: {
      name: player2 || "RG Sharma",
      runs: 4914,
      strike_rate: 131.0
    }
  });
});

// Search routes
app.get('/api/search', (req, res) => {
  const { q } = req.query;
  
  if (!q) {
    return res.status(400).json({ error: 'Search query is required' });
  }
  
  const players = samplePlayers.filter(p => 
    p.name.toLowerCase().includes(q.toLowerCase())
  );
  
  const teams = sampleTeams.filter(t => 
    t.team_name.toLowerCase().includes(q.toLowerCase())
  );
  
  res.json({ players, teams, matches: [] });
});

const PORT = process.env.PORT || 5000;
app.listen(PORT, () => {
  console.log(`\n${'='.repeat(60)}`);
  console.log(`🏏 IPL Analytics API - DEMO MODE`);
  console.log(`${'='.repeat(60)}`);
  console.log(`✅ Server running on: http://localhost:${PORT}`);
  console.log(`✅ Health check: http://localhost:${PORT}/api/health`);
  console.log(`✅ Teams: http://localhost:${PORT}/api/teams`);
  console.log(`✅ Players: http://localhost:${PORT}/api/players`);
  console.log(`\n⚠️  NOTE: Running with sample data (MongoDB not required)`);
  console.log(`📝 Install MongoDB for full functionality with real data`);
  console.log(`${'='.repeat(60)}\n`);
});
