import { createContext, useContext, useState, useEffect } from 'react'
import { authService } from '../services/authService'

const AuthContext = createContext()

export const useAuth = () => {
  const context = useContext(AuthContext)
  if (!context) {
    throw new Error('useAuth must be used within AuthProvider')
  }
  return context
}

export const AuthProvider = ({ children }) => {
  const [user, setUser] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem('token')
    const savedUser = localStorage.getItem('user')
    
    if (token && savedUser) {
      setUser(JSON.parse(savedUser))
      // Verify token is still valid
      authService.getCurrentUser()
        .then((userData) => {
          setUser(userData)
          localStorage.setItem('user', JSON.stringify(userData))
        })
        .catch(() => {
          localStorage.removeItem('token')
          localStorage.removeItem('user')
          setUser(null)
        })
        .finally(() => setLoading(false))
    } else {
      setLoading(false)
    }
  }, [])

  const login = async (email, password) => {
    const data = await authService.login(email, password)
    const { access_token, user: userData } = data
    if (!access_token || typeof access_token !== 'string') {
      throw new Error('Login response missing access_token')
    }
    // Store token immediately and verify it's stored
    localStorage.setItem('token', access_token)
    const storedToken = localStorage.getItem('token')
    if (!storedToken || storedToken !== access_token) {
      throw new Error('Failed to store authentication token')
    }
    // Use user from response if available, otherwise fetch
    const profile = userData || await authService.getCurrentUser()
    setUser(profile)
    localStorage.setItem('user', JSON.stringify(profile))
    return profile
  }

  const logout = () => {
    localStorage.removeItem('token')
    localStorage.removeItem('user')
    setUser(null)
  }

  const value = {
    user,
    login,
    logout,
    loading,
  }

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>
}
