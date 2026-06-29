import React, {useEffect, useState} from 'react'

export default function Lessons(){
  const [items, setItems] = useState([])
  useEffect(()=>{
    fetch('/api/lessons').then(r=>r.json()).then(setItems).catch(()=>{})
  },[])
  return (
    <div>
      <h2>Giáo Lý</h2>
      <ul className="list">
        {items.map(it=> <li key={it.id}>{it.title}</li>)}
      </ul>
    </div>
  )
}
