const express = require('express');
const router = express.Router();
const Delivery = require('../models/Delivery');

// Boundary analysis
router.get('/boundaries', async (req, res) => {
  try {
    const { player, team } = req.query;
    const filter = {};

    if (player) filter.batsman = new RegExp(player, 'i');

    const deliveries = await Delivery.find(filter);
    const fours = deliveries.filter(d => d.is_four).length;
    const sixes = deliveries.filter(d => d.is_six).length;

    res.json({
      player: player || 'All Players',
      fours,
      sixes,
      total_boundaries: fours + sixes
    });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

// Wicket analysis
router.get('/wickets', async (req, res) => {
  try {
    const wickets = await Delivery.aggregate([
      { $match: { is_wicket: true } },
      { $group: { _id: '$bowler', wickets: { $sum: 1 } } },
      { $sort: { wickets: -1 } },
      { $limit: 20 }
    ]);

    const result = wickets.map(w => ({
      bowler: w._id,
      wickets: w.wickets
    }));

    res.json(result);
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

// Run rate trends
router.get('/runrate', async (req, res) => {
  try {
    const powerplay = await Delivery.aggregate([
      { $match: { over: { $lte: 6 } } },
      { $group: { _id: null, runs: { $sum: '$total_runs' }, balls: { $sum: 1 } } }
    ]);

    const middle = await Delivery.aggregate([
      { $match: { over: { $gt: 6, $lte: 15 } } },
      { $group: { _id: null, runs: { $sum: '$total_runs' }, balls: { $sum: 1 } } }
    ]);

    const death = await Delivery.aggregate([
      { $match: { over: { $gt: 15 } } },
      { $group: { _id: null, runs: { $sum: '$total_runs' }, balls: { $sum: 1 } } }
    ]);

    res.json({
      powerplay_runrate: powerplay[0] ? ((powerplay[0].runs / powerplay[0].balls) * 6).toFixed(2) : 0,
      middle_overs_runrate: middle[0] ? ((middle[0].runs / middle[0].balls) * 6).toFixed(2) : 0,
      death_overs_runrate: death[0] ? ((death[0].runs / death[0].balls) * 6).toFixed(2) : 0
    });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

module.exports = router;
