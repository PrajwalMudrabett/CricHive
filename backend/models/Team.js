const mongoose = require('mongoose');

const teamSchema = new mongoose.Schema({
  team_id: { type: Number, required: true, unique: true },
  team_name: { type: String, required: true },
  short_name: { type: String, required: true },
  home_venue: String,
  titles_won: { type: Number, default: 0 },
  captain_history: [String],
  founded_year: Number
}, { timestamps: true });

module.exports = mongoose.model('Team', teamSchema);
