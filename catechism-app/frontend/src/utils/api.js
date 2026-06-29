export default function apiFetch(path, options={}){
  const token = localStorage.getItem('token')
  const headers = options.headers || {}
  if(token) headers['Authorization'] = 'Bearer ' + token
  headers['Content-Type'] = headers['Content-Type'] || 'application/json'
  return fetch(path, {...options, headers})
}
