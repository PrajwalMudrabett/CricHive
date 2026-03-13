const mongoose = require('mongoose');

const deliverySchema = new mongoose.Schema({
  match_id: { type: Number, required: true },
  inning: { type: Number, required: true },
  over: { type: Number, required: true },
  ball: { type: Number, required: true },
  batsman: { type: String, required: true },
  non_striker: String,
  bowler: { type: String, required: true },
  batsman_runs: { type: Number, default: 0 },
  extra_runs: { type: Number, default: 0 },
  total_runs: { type: Number, default: 0 },
  is_boundary: { type: Boolean, default: false },
  is_four: { type: Boolean, default: false },
  is_six: { type: Boolean, default: false },
  is_wicket: { type: Boolean, default: false },
  dismissal_kind: String,
  player_dismissed: String
});

deliverySchema.index({ match_id: 1, inning: 1, over: 1, ball: 1 });

module.exports = mongoose.model('Delivery', deliverySchema);
