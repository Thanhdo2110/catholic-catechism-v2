import React, {useState, useContext} from 'react'
import { AuthContext } from '../AuthContext'
import { useEffect } from 'react'


export default function Login({onSuccess}){
  const [email,setEmail] = useState('')
  const [password,setPassword] = useState('')
  const [loading,setLoading] = useState(false)
  const {setToken} = useContext(AuthContext)

  const submit = async ()=>{
    if(!email || !password){ alert('Vui lòng nhập email và mật khẩu'); return }
    try{
      setLoading(true)
      const res = await fetch('/api/auth/login', {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify({email,password})})
      const data = await res.json()
      if(data.access_token){
        setToken(data.access_token)
        if(onSuccess) onSuccess()
      } else {
        alert('Login failed')
      }
    }catch(e){alert('Error')}
    finally{setLoading(false)}
  }

  useEffect(()=>{
    // handle token passed via redirect
    const params = new URLSearchParams(window.location.search)
    const t = params.get('token')
    if(t){
      setToken(t)
      params.delete('token')
      const url = window.location.pathname + (params.toString()?('?'+params.toString()):'')
      window.history.replaceState({}, document.title, url)
      if(onSuccess) onSuccess()
    }
  },[])

  return (
    <div className="card">
      <h2>Đăng nhập</h2>
      <input placeholder="Email" value={email} onChange={e=>setEmail(e.target.value)} />
      <input placeholder="Mật khẩu" type="password" value={password} onChange={e=>setPassword(e.target.value)} />
      <div style={{marginTop:8}}>
        <button className="button" onClick={submit} disabled={loading}>{loading ? 'Đang...' : 'Đăng nhập'}</button>
      </div>
      <div style={{marginTop:12,display:'flex',gap:8}}>
        <button className="button" onClick={()=>window.location='/api/auth/google'}>Google</button>
        <button className="button" onClick={()=>window.location='/api/auth/facebook'}>Facebook</button>
      </div>
    </div>
  )
}
