import React, {createContext, useState, useEffect} from 'react'

export const AuthContext = createContext()

export function AuthProvider({children}){
  const [token, setToken] = useState(localStorage.getItem('token'))
  const [user, setUser] = useState(null)

  useEffect(()=>{
    if(token){
      localStorage.setItem('token', token)
      fetch('/api/me', {headers:{'Authorization':'Bearer '+token}}).then(r=>r.json()).then(d=>{
        if(d && d.id) setUser(d)
      }).catch(()=>setUser(null))
    } else {
      localStorage.removeItem('token')
      setUser(null)
    }
  },[token])

  const logout = ()=> setToken(null)

  return (
    <AuthContext.Provider value={{token,setToken,user,logout}}>
      {children}
    </AuthContext.Provider>
  )
}
