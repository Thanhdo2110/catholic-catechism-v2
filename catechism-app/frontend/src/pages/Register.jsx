import React, {useState, useContext} from 'react'
import { AuthContext } from '../AuthContext'

export default function Register({onSuccess}){
  const [email,setEmail] = useState('')
  const [password,setPassword] = useState('')
  const {setToken} = useContext(AuthContext)

  const submit = async ()=>{
    if(!email || !password){ alert('Vui lòng nhập email và mật khẩu'); return }
    try{
      setLoading(true)
      const res = await fetch('/api/auth/register', {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify({email,password})})
      const data = await res.json()
      if(data.access_token){
        setToken(data.access_token)
        if(onSuccess) onSuccess()
      } else {
        alert('Register failed')
      }
    }catch(e){alert('Error')}
    finally{setLoading(false)}
  }

  return (
    <div className="card">
      <h2>Đăng ký</h2>
      <input placeholder="Email" value={email} onChange={e=>setEmail(e.target.value)} />
      <input placeholder="Mật khẩu" type="password" value={password} onChange={e=>setPassword(e.target.value)} />
      <div style={{marginTop:8}}>
        <button className="button" onClick={submit} disabled={loading}>{loading ? 'Đang...' : 'Đăng ký'}</button>
      </div>
    </div>
  )
}
