import { useEffect, useState } from 'react'
import { useParams } from 'react-router-dom'
import axios from 'axios'

function MatchDetailPage() {
  const { matchId } = useParams()
  const [match, setMatch] = useState(null)
  const [deliveries, setDeliveries] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchMatchData()
  }, [matchId])

  const fetchMatchData = async () => {
    try {
      const [matchRes, deliveriesRes] = await Promise.all([
        axios.get(`/api/matches/${matchId}`),
        axios.get(`/api/matches/${matchId}/deliveries`)
      ])
      setMatch(matchRes.data)
      setDeliveries(deliveriesRes.data)
      setLoading(false)
    } catch (error) {
      console.error('Error fetching match data:', error)
      setLoading(false)
    }
  }

  if (loading) return <div className="container mx-auto px-4 py-8">Loading...</div>
  if (!match) return <div className="container mx-auto px-4 py-8">Match not found</div>

  return (
    <div className="container mx-auto px-4 py-8">
      <div className="bg-white rounded-lg shadow-md p-8 mb-8">
        <p className="text-sm text-gray-500 mb-2">Season {match.season}</p>
        <h1 className="text-4xl font-bold text-gray-800 mb-4">
          {match.team1} vs {match.team2}
        </h1>
        <div className="grid md:grid-cols-2 gap-4 text-gray-600">
          <p>Venue: {match.venue}</p>
          <p>Winner: <span className="text-green-600 font-semibold">{match.winner}</span></p>
          <p>Toss Winner: {match.toss_winner}</p>
          <p>Toss Decision: {match.toss_decision}</p>
          <p>Player of Match: {match.player_of_match}</p>
        </div>
      </div>

      <div className="bg-white rounded-lg shadow-md p-8">
        <h2 className="text-2xl font-bold text-gray-800 mb-6">Ball-by-Ball Data</h2>
        <p className="text-gray-600">Total Deliveries: {deliveries.length}</p>
        <p className="text-sm text-gray-500 mt-2">
          Detailed ball-by-ball analysis available
        </p>
      </div>
    </div>
  )
}

export default MatchDetailPage
