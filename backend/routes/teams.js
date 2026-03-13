const express = require('express');
const router = express.Router();
const Team = require('../models/Team');
const Match = require('../models/Match');

// Get all teams
router.get('/', async (req, res) => {
  try {
    const teams = await Team.find().select('team_id team_name short_name titles_won');
    res.json(teams);
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

// Get team details
router.get('/:teamId', async (req, res) => {
  try {
    const team = await Team.findOne({ team_id: req.params.teamId });
    if (!team) {
      return res.status(404).json({ error: 'Team not found' });
    }
    res.json(team);
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

// Get team statistics
router.get('/:teamId/stats', async (req, res) => {
  try {
    const teamName = await Team.findOne({ team_id: req.params.teamId }).select('team_name');
    if (!teamName) {
      return res.status(404).json({ error: 'Team not found' });
    }

    const matches = await Match.find({
      $or: [{ team1: teamName.team_name }, { team2: teamName.team_name }]
    });

    const wins = matches.filter(m => m.winner === teamName.team_name).length;
    const losses = matches.length - wins;
    const win_percentage = matches.length > 0 ? ((wins / matches.length) * 100).toFixed(2) : 0;

    res.json({
      matches_played: matches.length,
      wins,
      losses,
      win_percentage: parseFloat(win_percentage),
      highest_score: 235 // This would be calculated from deliveries
    });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

module.exports = router;
