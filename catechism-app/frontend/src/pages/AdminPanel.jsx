import React, {useEffect, useState} from 'react'

export default function AdminPanel(){
  const [users, setUsers] = useState([])
  const [lesson, setLesson] = useState({title:'',slug:'',content:''})
  const [loading, setLoading] = useState(false)

  useEffect(()=>{
    fetch('/api/admin/users').then(r=>r.json()).then(setUsers).catch(()=>{})
  },[])

  const createLesson = ()=>{
    setLoading(true)
    fetch('/api/admin/lessons', {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify(lesson)}).then(r=>r.json()).then(()=>alert('Tạo xong')).catch(e=>alert('Lỗi')).finally(()=>setLoading(false))
  }

  const promote = (id)=>{
    setLoading(true)
    fetch('/api/admin/users/'+id+'/promote', {method:'POST'}).then(r=>r.json()).then(()=>alert('Promoted')).catch(()=>alert('Lỗi')).finally(()=>setLoading(false))
  }

  return (
    <div>
      <h2>Admin</h2>
      <section>
        <h3>Người dùng</h3>
        <ul className="list">
          {users.map(u=> <li key={u.id}>{u.email} — {u.is_admin ? 'Admin' : 'User'} <button onClick={()=>promote(u.id)}>Promote</button></li>)}
        </ul>
      </section>
      <section>
        <h3>Tạo lesson</h3>
        <input placeholder="Title" value={lesson.title} onChange={e=>setLesson({...lesson,title:e.target.value})} />
        <input placeholder="Slug" value={lesson.slug} onChange={e=>setLesson({...lesson,slug:e.target.value})} />
        <textarea placeholder="Content" value={lesson.content} onChange={e=>setLesson({...lesson,content:e.target.value})} />
        <div><button onClick={createLesson}>Tạo</button></div>
      </section>
    </div>
  )
}
