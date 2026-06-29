import React, {useEffect, useState} from 'react'

export default function QuizPlayer({quizId}){
  const [quiz, setQuiz] = useState(null)
  const [answers, setAnswers] = useState({})
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)

  useEffect(()=>{
    if(!quizId) return
    fetch('/api/quizzes/'+quizId).then(r=>r.json()).then(setQuiz).catch(()=>{})
  },[quizId])

  const select = (qid, cid)=>{
    setAnswers(a=>({...a,[qid]:cid}))
  }

  const submit = ()=>{
    setLoading(true)
    fetch('/api/quizzes/'+quizId+'/submit', {method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({answers})}).then(r=>r.json()).then(setResult).finally(()=>setLoading(false))
  }

  if(!quiz) return <div>Loading...</div>
  return (
    <div>
      <h2>{quiz.title}</h2>
      {quiz.questions.map(q=> (
        <div key={q.id} className="card" style={{padding:12,marginBottom:12}}>
          <div><strong>{q.text}</strong></div>
          <div>
            {q.choices.map(c=> (
              <label key={c.id} style={{display:'block',marginTop:6}}>
                <input type="radio" name={q.id} onChange={()=>select(q.id,c.id)} checked={String(answers[q.id])===String(c.id)} /> {c.text}
              </label>
            ))}
          </div>
        </div>
      ))}
      <div>
        <button className="button" onClick={submit} disabled={loading}>{loading ? 'Đang gửi...' : 'Nộp bài'}</button>
      </div>
      {result && <div className="result">Điểm: {result.score}/{result.total}</div>}
    </div>
  )
}
