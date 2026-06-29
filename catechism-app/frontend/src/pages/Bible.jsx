import React, {useState} from 'react'

export default function Bible(){
  const [q,setQ] = useState('')
  const [results,setResults] = useState([])
  const search = ()=>{
    fetch('/api/bible/search?q='+encodeURIComponent(q)).then(r=>r.json()).then(setResults)
  }
  return (
    <div>
      <h2>Kinh Thánh</h2>
      <div className="search">
        <input value={q} onChange={e=>setQ(e.target.value)} placeholder="Tìm kiếm..." />
        <button onClick={search}>Tìm</button>
      </div>
      <ul className="verses">
        {results.map((v,i)=>(
          <li key={i}><strong>{v.book} {v.chapter}:{v.verse}</strong> — {v.text_vi}</li>
        ))}
      </ul>
    </div>
  )
}
