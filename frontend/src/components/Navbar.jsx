import { Link } from 'react-router-dom'
import { useState } from 'react'

function Navbar() {
  const [searchQuery, setSearchQuery] = useState('')

  const handleSearch = (e) => {
    e.preventDefault()
    // Implement search functionality
    console.log('Searching for:', searchQuery)
  }

  return (
    <nav className="bg-blue-900 text-white shadow-lg">
      <div className="container mx-auto px-4">
        <div className="flex items-center justify-between h-16">
          <Link to="/" className="text-2xl font-bold">
            IPL Analytics
          </Link>
          
          <div className="hidden md:flex space-x-6">
            <Link to="/" className="hover:text-blue-300">Home</Link>
            <Link to="/matches" className="hover:text-blue-300">Matches</Link>
            <Link to="/teams" className="hover:text-blue-300">Teams</Link>
            <Link to="/players" className="hover:text-blue-300">Players</Link>
            <Link to="/analytics" className="hover:text-blue-300">Analytics</Link>
            <Link to="/compare" className="hover:text-blue-300">Compare</Link>
          </div>

          <form onSubmit={handleSearch} className="hidden md:block">
            <input
              type="text"
              placeholder="Search players, teams..."
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              className="px-4 py-2 rounded-lg text-gray-900 focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
          </form>
        </div>
      </div>
    </nav>
  )
}

export default Navbar
