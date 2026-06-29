import React, {useEffect, useState} from 'react'

export default function QuizList({onOpen}){
  const [list, setList] = useState([])
  useEffect(()=>{
    fetch('/api/quizzes').then(r=>r.json()).then(setList).catch(()=>{})
  },[])
  return (
    <div>
      <h2>Quiz</h2>
      <ul className="list">
        {list.map(q=> (
          <li key={q.id}>
            <div style={{display:'flex',justifyContent:'space-between',alignItems:'center'}}>
              <div>{q.title}</div>
              <button onClick={()=>onOpen(q.id)}>Bắt đầu</button>
            </div>
          </li>
        ))}
      </ul>
    </div>
  )
}
