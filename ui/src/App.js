export default function App() {
  const [companies, setCompanies] = React.useState([])

  async function fetchSynthetic() {
    try {
      const res = await fetch('http://localhost:8000/ingest/synthetic?count=3', { method: 'POST' })
      const data = await res.json()
      setCompanies(data.companies || [])
    } catch (err) {
      console.error(err)
    }
  }

  return (
    <div className="min-h-screen flex flex-col items-center justify-start bg-gray-900 p-8">
      <h1 className="text-4xl font-bold text-green-400 mb-6">🚀 AI Analyst Platform</h1>
      <button onClick={fetchSynthetic} className="px-4 py-2 bg-green-500 rounded text-white mb-4">Generate Synthetic Companies</button>
      <div className="w-full max-w-4xl">
        {companies.length === 0 ? (
          <p className="text-gray-300">No companies yet. Click the button to generate synthetic data.</p>
        ) : (
          <ul className="space-y-4">
            {companies.map((c) => (
              <li key={c.id} className="p-4 bg-gray-800 rounded">
                <div className="text-white font-semibold">{c.normalized_name}</div>
                <div className="text-gray-400 text-sm">{c.short_description}</div>
              </li>
            ))}
          </ul>
        )}
      </div>
    </div>
  )
}
