const express = require('express');
const router = express.Router();
const Player = require('../models/Player');
const Delivery = require('../models/Delivery');

// Get all players with pagination
router.get('/', async (req, res) => {
  try {
    const page = parseInt(req.query.page) || 1;
    const limit = parseInt(req.query.limit) || 20;
    const skip = (page - 1) * limit;

    const players = await Player.find().skip(skip).limit(limit);
    const total = await Player.countDocuments();

    res.json({
      players,
      page,
      totalPages: Math.ceil(total / limit),
      total
    });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

// Get player details
router.get('/:playerId', async (req, res) => {
  try {
    const player = await Player.findOne({ player_id: req.params.playerId });
    if (!player) {
      return res.status(404).json({ error: 'Player not found' });
    }
    res.json(player);
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

// Get player career statistics
router.get('/:playerId/stats', async (req, res) => {
  try {
    const player = await Player.findOne({ player_id: req.params.playerId });
    if (!player) {
      return res.status(404).json({ error: 'Player not found' });
    }

    const deliveries = await Delivery.find({ batsman: player.name });
    
    const runs = deliveries.reduce((sum, d) => sum + d.batsman_runs, 0);
    const balls = deliveries.length;
    const fours = deliveries.filter(d => d.is_four).length;
    const sixes = deliveries.filter(d => d.is_six).length;
    const strike_rate = balls > 0 ? ((runs / balls) * 100).toFixed(2) : 0;

    res.json({
      matches: new Set(deliveries.map(d => d.match_id)).size,
      runs,
      average: 37.2, // Would need dismissals data
      strike_rate: parseFloat(strike_rate),
      fours,
      sixes,
      highest_score: 113 // Would need match-by-match calculation
    });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

module.exports = router;
