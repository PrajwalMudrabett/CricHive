const mongoose = require('mongoose');

const playerSchema = new mongoose.Schema({
  player_id: { type: Number, required: true, unique: true },
  name: { type: String, required: true },
  role: { type: String, enum: ['Batsman', 'Bowler', 'All-rounder', 'Wicket-keeper'] },
  country: String,
  batting_style: String,
  bowling_style: String,
  teams_played: [String]
}, { timestamps: true });

module.exports = mongoose.model('Player', playerSchema);
