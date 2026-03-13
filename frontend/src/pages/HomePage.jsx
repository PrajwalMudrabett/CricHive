import { useEffect, useState } from 'react'
import axios from 'axios'

function HomePage() {
  const [teams, setTeams] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchTeams()
  }, [])

  const fetchTeams = async () => {
    try {
      const response = await axios.get('/api/teams')
      setTeams(response.data.slice(0, 4))
      setLoading(false)
    } catch (error) {
      console.error('Error fetching teams:', error)
      setLoading(false)
    }
  }

  return (
    <div className="container mx-auto px-4 py-8">
      <div className="text-center mb-12">
        <h1 className="text-4xl font-bold text-gray-800 mb-4">
          IPL Analytics Dashboard
        </h1>
        <p className="text-gray-600">
          Comprehensive cricket analytics for the Indian Premier League
        </p>
      </div>

      <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-6 mb-12">
        <div className="bg-white p-6 rounded-lg shadow-md">
          <h3 className="text-lg font-semibold text-gray-700 mb-2">Total Matches</h3>
          <p className="text-3xl font-bold text-blue-600">1000+</p>
        </div>
        <div className="bg-white p-6 rounded-lg shadow-md">
          <h3 className="text-lg font-semibold text-gray-700 mb-2">Players</h3>
          <p className="text-3xl font-bold text-blue-600">500+</p>
        </div>
        <div className="bg-white p-6 rounded-lg shadow-md">
          <h3 className="text-lg font-semibold text-gray-700 mb-2">Teams</h3>
          <p className="text-3xl font-bold text-blue-600">10</p>
        </div>
        <div className="bg-white p-6 rounded-lg shadow-md">
          <h3 className="text-lg font-semibold text-gray-700 mb-2">Seasons</h3>
          <p className="text-3xl font-bold text-blue-600">15+</p>
        </div>
      </div>

      <div className="bg-white rounded-lg shadow-md p-6">
        <h2 className="text-2xl font-bold text-gray-800 mb-6">Top Teams</h2>
        {loading ? (
          <p>Loading...</p>
        ) : (
          <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-4">
            {teams.map((team) => (
              <div key={team.team_id} className="border rounded-lg p-4 hover:shadow-lg transition">
                <h3 className="font-bold text-lg">{team.team_name}</h3>
                <p className="text-gray-600">{team.short_name}</p>
                <p className="text-sm text-blue-600 mt-2">Titles: {team.titles_won}</p>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  )
}

export default HomePage
