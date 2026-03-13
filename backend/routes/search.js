const express = require('express');
const router = express.Router();
const Player = require('../models/Player');
const Team = require('../models/Team');
const Match = require('../models/Match');

// Global search
router.get('/', async (req, res) => {
  try {
    const { q } = req.query;

    if (!q) {
      return res.status(400).json({ error: 'Search query is required' });
    }

    const searchRegex = new RegExp(q, 'i');

    const players = await Player.find({ name: searchRegex })
      .select('player_id name role')
      .limit(5);

    const teams = await Team.find({ team_name: searchRegex })
      .select('team_id team_name short_name')
      .limit(5);

    const matches = await Match.find({
      $or: [
        { team1: searchRegex },
        { team2: searchRegex },
        { venue: searchRegex }
      ]
    })
    .select('match_id season team1 team2 winner')
    .limit(5);

    res.json({ players, teams, matches });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

module.exports = router;
