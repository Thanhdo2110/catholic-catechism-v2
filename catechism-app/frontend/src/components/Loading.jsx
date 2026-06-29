import React from 'react'

export default function Loading({size=32}){
  const s = {width:size,height:size,borderRadius:'50%',border:'4px solid rgba(0,0,0,0.08)',borderTopColor:'var(--accent)',animation:'spin 1s linear infinite'}
  return <div style={s} aria-hidden="true"></div>
}
