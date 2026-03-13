const express = require('express');
const router = express.Router();
const Player = require('../models/Player');
const Delivery = require('../models/Delivery');

// Compare players
router.get('/players', async (req, res) => {
  try {
    const { player1, player2 } = req.query;

    if (!player1 || !player2) {
      return res.status(400).json({ error: 'Both player1 and player2 are required' });
    }

    const p1 = await Player.findOne({ name: new RegExp(player1, 'i') });
    const p2 = await Player.findOne({ name: new RegExp(player2, 'i') });

    if (!p1 || !p2) {
      return res.status(404).json({ error: 'One or both players not found' });
    }

    const p1Deliveries = await Delivery.find({ batsman: p1.name });
    const p2Deliveries = await Delivery.find({ batsman: p2.name });

    const p1Stats = {
      name: p1.name,
      runs: p1Deliveries.reduce((sum, d) => sum + d.batsman_runs, 0),
      strike_rate: ((p1Deliveries.reduce((sum, d) => sum + d.batsman_runs, 0) / p1Deliveries.length) * 100).toFixed(2)
    };

    const p2Stats = {
      name: p2.name,
      runs: p2Deliveries.reduce((sum, d) => sum + d.batsman_runs, 0),
      strike_rate: ((p2Deliveries.reduce((sum, d) => sum + d.batsman_runs, 0) / p2Deliveries.length) * 100).toFixed(2)
    };

    res.json({ player1: p1Stats, player2: p2Stats });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

module.exports = router;
