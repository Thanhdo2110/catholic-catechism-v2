import React, {useContext} from 'react'
import { AuthContext } from '../AuthContext'

export default function Navbar({onNavigate}){
  const {user, logout} = useContext(AuthContext)
  return (
    <header className="navbar">
      <div className="brand" onClick={()=>onNavigate('home')}>Học Giáo Lý & Kinh Thánh</div>
      <nav>
        <button onClick={()=>onNavigate('lessons')}>Giáo Lý</button>
        <button onClick={()=>onNavigate('bible')}>Kinh Thánh</button>
        <button onClick={()=>onNavigate('quizzes')}>Quiz</button>
        <button onClick={()=>onNavigate('flashcards')}>Flashcards</button>
        <button onClick={()=>onNavigate('dashboard')}>Dashboard</button>
        {user && user.is_admin && <button onClick={()=>onNavigate('admin')}>Admin</button>}
      </nav>
      <div style={{display:'flex',gap:8,alignItems:'center'}}>
        {user ? (
          <>
            <div>{user.display_name || user.email}</div>
            <button onClick={logout}>Logout</button>
          </>
        ) : (
          <>
            <button onClick={()=>onNavigate('login')}>Login</button>
            <button onClick={()=>onNavigate('register')}>Sign up</button>
          </>
        )}
      </div>
    </header>
  )
}
