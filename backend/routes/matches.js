const express = require('express');
const router = express.Router();
const Match = require('../models/Match');
const Delivery = require('../models/Delivery');

// Get all matches with filters
router.get('/', async (req, res) => {
  try {
    const { season, team, venue } = req.query;
    const filter = {};

    if (season) filter.season = parseInt(season);
    if (venue) filter.venue = new RegExp(venue, 'i');
    if (team) {
      filter.$or = [
        { team1: new RegExp(team, 'i') },
        { team2: new RegExp(team, 'i') }
      ];
    }

    const matches = await Match.find(filter).sort({ date: -1 });
    res.json(matches);
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

// Get match details
router.get('/:matchId', async (req, res) => {
  try {
    const match = await Match.findOne({ match_id: req.params.matchId });
    if (!match) {
      return res.status(404).json({ error: 'Match not found' });
    }
    res.json(match);
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

// Get ball-by-ball match data
router.get('/:matchId/deliveries', async (req, res) => {
  try {
    const deliveries = await Delivery.find({ match_id: req.params.matchId })
      .sort({ inning: 1, over: 1, ball: 1 });
    
    res.json(deliveries);
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

module.exports = router;
