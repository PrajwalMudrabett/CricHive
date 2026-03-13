import { useState } from 'react'
import axios from 'axios'

function ComparePage() {
  const [player1, setPlayer1] = useState('')
  const [player2, setPlayer2] = useState('')
  const [comparison, setComparison] = useState(null)
  const [loading, setLoading] = useState(false)

  const handleCompare = async (e) => {
    e.preventDefault()
    if (!player1 || !player2) return

    setLoading(true)
    try {
      const response = await axios.get(`/api/compare/players?player1=${player1}&player2=${player2}`)
      setComparison(response.data)
      setLoading(false)
    } catch (error) {
      console.error('Error comparing players:', error)
      setLoading(false)
    }
  }

  return (
    <div className="container mx-auto px-4 py-8">
      <h1 className="text-3xl font-bold text-gray-800 mb-8">Compare Players</h1>

      <div className="bg-white rounded-lg shadow-md p-8 mb-8">
        <form onSubmit={handleCompare} className="grid md:grid-cols-3 gap-4">
          <input
            type="text"
            placeholder="Player 1 name"
            value={player1}
            onChange={(e) => setPlayer1(e.target.value)}
            className="px-4 py-2 border rounded-lg"
          />
          <input
            type="text"
            placeholder="Player 2 name"
            value={player2}
            onChange={(e) => setPlayer2(e.target.value)}
            className="px-4 py-2 border rounded-lg"
          />
          <button
            type="submit"
            className="px-6 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700"
          >
            Compare
          </button>
        </form>
      </div>

      {loading && <p>Loading comparison...</p>}

      {comparison && (
        <div className="grid md:grid-cols-2 gap-8">
          <div className="bg-white rounded-lg shadow-md p-8">
            <h2 className="text-2xl font-bold text-gray-800 mb-6">{comparison.player1.name}</h2>
            <div className="space-y-4">
              <div className="flex justify-between">
                <span className="text-gray-600">Runs</span>
                <span className="font-bold text-gray-800">{comparison.player1.runs}</span>
              </div>
              <div className="flex justify-between">
                <span className="text-gray-600">Strike Rate</span>
                <span className="font-bold text-gray-800">{comparison.player1.strike_rate}</span>
              </div>
            </div>
          </div>

          <div className="bg-white rounded-lg shadow-md p-8">
            <h2 className="text-2xl font-bold text-gray-800 mb-6">{comparison.player2.name}</h2>
            <div className="space-y-4">
              <div className="flex justify-between">
                <span className="text-gray-600">Runs</span>
                <span className="font-bold text-gray-800">{comparison.player2.runs}</span>
              </div>
              <div className="flex justify-between">
                <span className="text-gray-600">Strike Rate</span>
                <span className="font-bold text-gray-800">{comparison.player2.strike_rate}</span>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  )
}

export default ComparePage
