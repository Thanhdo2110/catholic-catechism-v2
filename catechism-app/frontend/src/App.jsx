import React, {useState} from 'react'
import Navbar from './components/Navbar'
import Home from './pages/Home'
import Lessons from './pages/Lessons'
import Bible from './pages/Bible'
import QuizList from './pages/QuizList'
import QuizPlayer from './pages/QuizPlayer'
import Flashcards from './pages/Flashcards'
import Dashboard from './pages/Dashboard'
import AdminPanel from './pages/AdminPanel'
import Login from './pages/Login'
import Register from './pages/Register'

export default function App(){
  const [route, setRoute] = useState('home')
  return (
    <div className="app">
      <Navbar onNavigate={setRoute} />
      <main className="container">
        {route === 'home' && <Home onNavigate={setRoute} />}
        {route === 'lessons' && <Lessons />}
        {route === 'bible' && <Bible />}
        {route === 'quizzes' && <QuizList onOpen={(id)=>setRoute(`quiz:${id}`)} />}
        {route.startsWith('quiz:') && <QuizPlayer quizId={route.split(':')[1]} />}
        {route === 'flashcards' && <Flashcards />}
        {route === 'dashboard' && <Dashboard />}
        {route === 'admin' && <AdminPanel />}
        {route === 'login' && <Login onSuccess={()=>setRoute('dashboard')} />}
        {route === 'register' && <Register onSuccess={()=>setRoute('dashboard')} />}
      </main>
    </div>
  )
}
