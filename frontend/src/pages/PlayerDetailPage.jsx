import { useEffect, useState } from 'react'
import { useParams } from 'react-router-dom'
import axios from 'axios'

function PlayerDetailPage() {
  const { playerId } = useParams()
  const [player, setPlayer] = useState(null)
  const [stats, setStats] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchPlayerData()
  }, [playerId])

  const fetchPlayerData = async () => {
    try {
      const [playerRes, statsRes] = await Promise.all([
        axios.get(`/api/players/${playerId}`),
        axios.get(`/api/players/${playerId}/stats`)
      ])
      setPlayer(playerRes.data)
      setStats(statsRes.data)
      setLoading(false)
    } catch (error) {
      console.error('Error fetching player data:', error)
      setLoading(false)
    }
  }

  if (loading) return <div className="container mx-auto px-4 py-8">Loading...</div>
  if (!player) return <div className="container mx-auto px-4 py-8">Player not found</div>

  return (
    <div className="container mx-auto px-4 py-8">
      <div className="bg-white rounded-lg shadow-md p-8 mb-8">
        <h1 className="text-4xl font-bold text-gray-800 mb-4">{player.name}</h1>
        <div className="grid md:grid-cols-2 gap-4 text-gray-600">
          <p>Role: {player.role}</p>
          <p>Country: {player.country}</p>
          <p>Batting Style: {player.batting_style}</p>
          <p>Bowling Style: {player.bowling_style}</p>
        </div>
      </div>

      {stats && (
        <div className="bg-white rounded-lg shadow-md p-8">
          <h2 className="text-2xl font-bold text-gray-800 mb-6">Career Statistics</h2>
          <div className="grid md:grid-cols-3 lg:grid-cols-4 gap-6">
            <div className="border-l-4 border-blue-600 pl-4">
              <p className="text-gray-600 text-sm">Matches</p>
              <p className="text-2xl font-bold text-gray-800">{stats.matches}</p>
            </div>
            <div className="border-l-4 border-green-600 pl-4">
              <p className="text-gray-600 text-sm">Runs</p>
              <p className="text-2xl font-bold text-gray-800">{stats.runs}</p>
            </div>
            <div className="border-l-4 border-purple-600 pl-4">
              <p className="text-gray-600 text-sm">Average</p>
              <p className="text-2xl font-bold text-gray-800">{stats.average}</p>
            </div>
            <div className="border-l-4 border-yellow-600 pl-4">
              <p className="text-gray-600 text-sm">Strike Rate</p>
              <p className="text-2xl font-bold text-gray-800">{stats.strike_rate}</p>
            </div>
            <div className="border-l-4 border-red-600 pl-4">
              <p className="text-gray-600 text-sm">Fours</p>
              <p className="text-2xl font-bold text-gray-800">{stats.fours}</p>
            </div>
            <div className="border-l-4 border-indigo-600 pl-4">
              <p className="text-gray-600 text-sm">Sixes</p>
              <p className="text-2xl font-bold text-gray-800">{stats.sixes}</p>
            </div>
            <div className="border-l-4 border-pink-600 pl-4">
              <p className="text-gray-600 text-sm">Highest Score</p>
              <p className="text-2xl font-bold text-gray-800">{stats.highest_score}</p>
            </div>
          </div>
        </div>
      )}
    </div>
  )
}

export default PlayerDetailPage
