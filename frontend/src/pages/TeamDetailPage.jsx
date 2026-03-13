import { useEffect, useState } from 'react'
import { useParams } from 'react-router-dom'
import axios from 'axios'

function TeamDetailPage() {
  const { teamId } = useParams()
  const [team, setTeam] = useState(null)
  const [stats, setStats] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchTeamData()
  }, [teamId])

  const fetchTeamData = async () => {
    try {
      const [teamRes, statsRes] = await Promise.all([
        axios.get(`/api/teams/${teamId}`),
        axios.get(`/api/teams/${teamId}/stats`)
      ])
      setTeam(teamRes.data)
      setStats(statsRes.data)
      setLoading(false)
    } catch (error) {
      console.error('Error fetching team data:', error)
      setLoading(false)
    }
  }

  if (loading) return <div className="container mx-auto px-4 py-8">Loading...</div>
  if (!team) return <div className="container mx-auto px-4 py-8">Team not found</div>

  return (
    <div className="container mx-auto px-4 py-8">
      <div className="bg-white rounded-lg shadow-md p-8 mb-8">
        <h1 className="text-4xl font-bold text-gray-800 mb-4">{team.team_name}</h1>
        <p className="text-xl text-gray-600 mb-2">{team.short_name}</p>
        <p className="text-gray-600">Home Venue: {team.home_venue}</p>
        <p className="text-blue-600 font-semibold mt-4">Titles Won: {team.titles_won}</p>
      </div>

      {stats && (
        <div className="bg-white rounded-lg shadow-md p-8">
          <h2 className="text-2xl font-bold text-gray-800 mb-6">Team Statistics</h2>
          <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-6">
            <div className="border-l-4 border-blue-600 pl-4">
              <p className="text-gray-600 text-sm">Matches Played</p>
              <p className="text-3xl font-bold text-gray-800">{stats.matches_played}</p>
            </div>
            <div className="border-l-4 border-green-600 pl-4">
              <p className="text-gray-600 text-sm">Wins</p>
              <p className="text-3xl font-bold text-gray-800">{stats.wins}</p>
            </div>
            <div className="border-l-4 border-red-600 pl-4">
              <p className="text-gray-600 text-sm">Losses</p>
              <p className="text-3xl font-bold text-gray-800">{stats.losses}</p>
            </div>
            <div className="border-l-4 border-purple-600 pl-4">
              <p className="text-gray-600 text-sm">Win %</p>
              <p className="text-3xl font-bold text-gray-800">{stats.win_percentage}%</p>
            </div>
          </div>
        </div>
      )}
    </div>
  )
}

export default TeamDetailPage
