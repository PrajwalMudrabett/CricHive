import { useEffect, useState } from 'react'
import { Link } from 'react-router-dom'
import axios from 'axios'

function TeamsPage() {
  const [teams, setTeams] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchTeams()
  }, [])

  const fetchTeams = async () => {
    try {
      const response = await axios.get('/api/teams')
      setTeams(response.data)
      setLoading(false)
    } catch (error) {
      console.error('Error fetching teams:', error)
      setLoading(false)
    }
  }

  if (loading) return <div className="container mx-auto px-4 py-8">Loading...</div>

  return (
    <div className="container mx-auto px-4 py-8">
      <h1 className="text-3xl font-bold text-gray-800 mb-8">IPL Teams</h1>
      
      <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
        {teams.map((team) => (
          <Link
            key={team.team_id}
            to={`/teams/${team.team_id}`}
            className="bg-white rounded-lg shadow-md p-6 hover:shadow-xl transition"
          >
            <h2 className="text-xl font-bold text-gray-800 mb-2">{team.team_name}</h2>
            <p className="text-gray-600 mb-4">{team.short_name}</p>
            <div className="flex justify-between text-sm">
              <span className="text-blue-600 font-semibold">Titles: {team.titles_won}</span>
            </div>
          </Link>
        ))}
      </div>
    </div>
  )
}

export default TeamsPage
