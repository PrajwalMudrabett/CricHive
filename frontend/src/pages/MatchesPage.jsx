import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import axios from 'axios'

function MatchesPage() {
  const [matches, setMatches] = useState([])
  const [loading, setLoading] = useState(true)
  const [season, setSeason] = useState('')

  useEffect(() => {
    fetchMatches()
  }, [season])

  const fetchMatches = async () => {
    try {
      const url = season ? `/api/matches?season=${season}` : '/api/matches'
      const response = await axios.get(url)
      setMatches(response.data.slice(0, 50))
      setLoading(false)
    } catch (error) {
      console.error('Error fetching matches:', error)
      setLoading(false)
    }
  }

  if (loading) return <div className="container mx-auto px-4 py-8">Loading...</div>

  return (
    <div className="container mx-auto px-4 py-8">
      <div className="flex justify-between items-center mb-8">
        <h1 className="text-3xl font-bold text-gray-800">IPL Matches</h1>
        <select
          value={season}
          onChange={(e) => setSeason(e.target.value)}
          className="px-4 py-2 border rounded-lg"
        >
          <option value="">All Seasons</option>
          {[2023, 2022, 2021, 2020, 2019, 2018].map(year => (
            <option key={year} value={year}>{year}</option>
          ))}
        </select>
      </div>
      
      <div className="space-y-4">
        {matches.map((match) => (
          <Link
            key={match.match_id}
            to={`/matches/${match.match_id}`}
            className="block bg-white rounded-lg shadow-md p-6 hover:shadow-xl transition"
          >
            <div className="flex justify-between items-center">
              <div>
                <p className="text-sm text-gray-500 mb-2">Season {match.season}</p>
                <h2 className="text-xl font-bold text-gray-800">
                  {match.team1} vs {match.team2}
                </h2>
                <p className="text-gray-600 mt-2">{match.venue}</p>
              </div>
              <div className="text-right">
                <p className="text-green-600 font-semibold">Winner: {match.winner}</p>
              </div>
            </div>
          </Link>
        ))}
      </div>
    </div>
  )
}

export default MatchesPage
