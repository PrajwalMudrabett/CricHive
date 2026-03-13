import { useEffect, useState } from 'react'
import axios from 'axios'

function AnalyticsPage() {
  const [runRates, setRunRates] = useState(null)
  const [wickets, setWickets] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchAnalytics()
  }, [])

  const fetchAnalytics = async () => {
    try {
      const [runRateRes, wicketsRes] = await Promise.all([
        axios.get('/api/analytics/runrate'),
        axios.get('/api/analytics/wickets')
      ])
      setRunRates(runRateRes.data)
      setWickets(wicketsRes.data.slice(0, 10))
      setLoading(false)
    } catch (error) {
      console.error('Error fetching analytics:', error)
      setLoading(false)
    }
  }

  if (loading) return <div className="container mx-auto px-4 py-8">Loading...</div>

  return (
    <div className="container mx-auto px-4 py-8">
      <h1 className="text-3xl font-bold text-gray-800 mb-8">IPL Analytics</h1>

      {runRates && (
        <div className="bg-white rounded-lg shadow-md p-8 mb-8">
          <h2 className="text-2xl font-bold text-gray-800 mb-6">Run Rate Analysis</h2>
          <div className="grid md:grid-cols-3 gap-6">
            <div className="border-l-4 border-blue-600 pl-4">
              <p className="text-gray-600 text-sm">Powerplay (1-6 overs)</p>
              <p className="text-3xl font-bold text-gray-800">{runRates.powerplay_runrate}</p>
            </div>
            <div className="border-l-4 border-green-600 pl-4">
              <p className="text-gray-600 text-sm">Middle Overs (7-15)</p>
              <p className="text-3xl font-bold text-gray-800">{runRates.middle_overs_runrate}</p>
            </div>
            <div className="border-l-4 border-red-600 pl-4">
              <p className="text-gray-600 text-sm">Death Overs (16-20)</p>
              <p className="text-3xl font-bold text-gray-800">{runRates.death_overs_runrate}</p>
            </div>
          </div>
        </div>
      )}

      <div className="bg-white rounded-lg shadow-md p-8">
        <h2 className="text-2xl font-bold text-gray-800 mb-6">Top Wicket Takers</h2>
        <div className="space-y-4">
          {wickets.map((bowler, index) => (
            <div key={index} className="flex justify-between items-center border-b pb-3">
              <span className="font-semibold text-gray-800">{bowler.bowler}</span>
              <span className="text-blue-600 font-bold">{bowler.wickets} wickets</span>
            </div>
          ))}
        </div>
      </div>
    </div>
  )
}

export default AnalyticsPage
