const mongoose = require('mongoose');

const matchSchema = new mongoose.Schema({
  match_id: { type: Number, required: true, unique: true },
  season: { type: Number, required: true },
  date: Date,
  team1: { type: String, required: true },
  team2: { type: String, required: true },
  winner: String,
  venue: String,
  toss_winner: String,
  toss_decision: String,
  result: String,
  player_of_match: String
}, { timestamps: true });

module.exports = mongoose.model('Match', matchSchema);
