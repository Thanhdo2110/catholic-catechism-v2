import React from 'react'

export default function Home({onNavigate}){
  return (
    <div>
      <h1>Chào mừng</h1>
      <p>Học Giáo Lý và tìm hiểu Kinh Thánh — bắt đầu lộ trình của bạn.</p>
      <div className="quick-actions">
        <button onClick={()=>onNavigate('lessons')}>Bắt đầu Học Giáo Lý</button>
        <button onClick={()=>onNavigate('bible')}>Đọc Kinh Thánh</button>
      </div>
    </div>
  )
}
