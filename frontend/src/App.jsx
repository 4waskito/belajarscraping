import { useState, useEffect } from 'react'
import './App.css'

function App() {
  const [news, setNews] = useState([])
  const [loading, setLoading] = useState(false)
  const [syncMessage, setSyncMessage] = useState('')

  const fetchNews = async () => {
    try {
      const response = await fetch('http://localhost:5000/api/news')
      const data = await response.json()
      setNews(data)
    } catch (error) {
      console.error(error)
    }
  }

  useEffect(() => {
    fetchNews()
  }, [])

  const handleSync = async () => {
    setLoading(true)
    setSyncMessage('')
    try {
      const response = await fetch('http://localhost:5000/api/sync')
      const data = await response.json()
      if (data.success) {
        setSyncMessage(`🔥 ${data.message} (${data.total_data} Berita Terkini)`)
        fetchNews()
      }
    } catch (error) {
      setSyncMessage('❌ Gagal menarik berita baru.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div style={{ padding: '20px', fontFamily: '"Segoe UI", Roboto, sans-serif', maxWidth: '1000px', margin: '0 auto', backgroundColor: '#f8f9fa', color: '#212529', minHeight: '100vh' }}>
      <header style={{ textAlign: 'center', marginBottom: '40px', borderBottom: '2px solid #000', paddingBottom: '20px' }}>
        <h1 style={{ fontSize: '36px', fontWeight: '900', letterSpacing: '-1px', margin: '0' }}>📰 TECH TRENDS MONITOR</h1>
        <p style={{ color: '#6c757d', fontStyle: 'italic' }}>Real-time Aggregate dari TechCrunch via Automated Python & Node.js Pipeline</p>
        
        <button 
          onClick={handleSync} 
          disabled={loading}
          style={{
            padding: '10px 20px',
            backgroundColor: loading ? '#6c757d' : '#00b55b',
            color: '#fff',
            border: 'none',
            fontSize: '14px',
            fontWeight: 'bold',
            cursor: 'pointer',
            marginTop: '15px',
            textTransform: 'uppercase'
          }}
        >
          {loading ? '⚡ MEMALAK DATA TECHCRUNCH...' : '🔄 Tarik Berita Terbaru'}
        </button>
        {syncMessage && <p style={{ color: '#00b55b', marginTop: '15px', fontWeight: 'bold' }}>{syncMessage}</p>}
      </header>

      <div style={{ display: 'flex', flexDirection: 'column', gap: '25px' }}>
        {news.map((item) => (
          <div key={item._id} style={{ backgroundColor: '#fff', padding: '20px', borderLeft: '5px solid #00b55b', boxShadow: '0 1px 3px rgba(0,0,0,0.05)' }}>
            <span style={{ fontSize: '12px', color: '#6c757d', fontWeight: 'bold' }}>🕒 {item.waktu}</span>
            <h2 style={{ margin: '5px 0 10px 0', fontSize: '22px', fontWeight: '700' }}>
              <a href={item.link} target="_blank" rel="noopener noreferrer" style={{ color: '#212529', textDecoration: 'none' }}>
                {item.judul}
              </a>
            </h2>
            <p style={{ color: '#495057', lineHeight: '1.6', margin: '0 0 10px 0' }}>{item.deskripsi}</p>
            <a href={item.link} target="_blank" rel="noopener noreferrer" style={{ fontSize: '12px', color: '#00b55b', fontWeight: 'bold', textDecoration: 'underline' }}>
              Baca Artikel Asli →
            </a>
          </div>
        ))}
      </div>
    </div>
  )
}

export default App