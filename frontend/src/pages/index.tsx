import { useEffect, useState } from 'react'

export default function Home() {
  const [status, setStatus] = useState<string>('Loading...')
  useEffect(() => {
    const url = process.env.NEXT_PUBLIC_BACKEND_URL || 'http://localhost:8000'
    fetch(`${url}/health`).then(async r => {
      const data = await r.json().catch(() => ({ status: 'error' }))
      setStatus(data.status || 'ok')
    }).catch(() => setStatus('unreachable'))
  }, [])

  return (
    <main style={{ padding: 24, fontFamily: 'sans-serif' }}>
      <h1>Utensil Rental Platform</h1>
      <p>Backend health: {status}</p>
    </main>
  )
}

