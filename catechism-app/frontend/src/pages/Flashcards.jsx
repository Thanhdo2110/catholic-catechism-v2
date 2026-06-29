import React, {useEffect, useState} from 'react'

export default function Flashcards(){
  const [cards, setCards] = useState([])
  const [index, setIndex] = useState(0)
  const [showBack, setShowBack] = useState(false)

  useEffect(()=>{
    fetch('/api/flashcards/review').then(r=>r.json()).then(setCards).catch(()=>{})
  },[])

  const [loading, setLoading] = useState(false)

  const review = (id, correct)=>{
    setLoading(true)
    fetch('/api/flashcards/'+id+'/review', {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify({correct})}).then(()=>{
      setCards(cs=>cs.filter(c=>c.id!==id))
      setShowBack(false)
    }).finally(()=>setLoading(false))
  }

  if(cards.length===0) return <div><h2>Flashcards</h2><p>Không có thẻ để ôn ngay.</p></div>
  const card = cards[index] || cards[0]
  return (
    <div>
      <h2>Flashcards — Ôn tập</h2>
      <div className="card" style={{padding:20}} onClick={()=>setShowBack(s=>!s)}>
        <div style={{fontSize:18}}>{showBack ? card.back : card.front}</div>
      </div>
      <div style={{marginTop:12}}>
        <button onClick={()=>review(card.id,false)}>Sai</button>
        <button onClick={()=>review(card.id,true)}>Đúng</button>
      </div>
    </div>
  )
}
