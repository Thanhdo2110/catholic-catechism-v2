import React, {useEffect, useState} from 'react'

export default function Dashboard(){
  const [progress, setProgress] = useState([])
  useEffect(()=>{
    fetch('/api/me/progress', {headers:{'Content-Type':'application/json'}}).then(r=>r.json()).then(setProgress).catch(()=>{})
  },[])
  return (
    <div>
      <h2>Dashboard</h2>
      <p>Tiến độ học của bạn</p>
      <ul className="list">
        {progress.map(p=> <li key={p.lesson_id}>Lesson {p.lesson_id} — {p.percent}% — streak: {p.streak}</li>)}
      </ul>
    </div>
  )
}
