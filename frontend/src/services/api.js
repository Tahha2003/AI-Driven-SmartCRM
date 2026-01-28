import axios from 'axios'

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

// Add token to requests (trim to avoid invisible chars; 401 often from missing/invalid token)
api.interceptors.request.use(
  (config) => {
    const token = (localStorage.getItem('token') || '').trim()
    if (token) {
      // Ensure headers object exists and set Authorization
      if (!config.headers) {
        config.headers = {}
      }
      config.headers.Authorization = `Bearer ${token}`
      // Debug: log if token exists (only in dev, remove in production)
      if (import.meta.env.DEV) {
        console.log(`[API] Sending request to ${config.url} with Authorization header`)
      }
    } else {
      // Debug: warn if no token for protected routes
      if (import.meta.env.DEV && config.url && !config.url.includes('/auth/login') && !config.url.includes('/auth/register')) {
        console.warn(`[API] No token found for request to ${config.url}`)
      }
    }
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

// Handle 401 errors: clear auth and redirect to login, unless the request
// asked to skip (e.g. dashboard/analytics so the page can show Retry).
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      const token = localStorage.getItem('token')
      // Debug: log 401 details in dev
      if (import.meta.env.DEV) {
        console.error(`[API] 401 Unauthorized for ${error.config?.url}`)
        console.error(`[API] Token exists: ${!!token}, Token length: ${token?.length || 0}`)
        console.error(`[API] Response detail:`, error.response?.data)
      }
      // Always clear invalid tokens to force re-login
      localStorage.removeItem('token')
      localStorage.removeItem('user')
      
      // Only redirect if not skipping auth redirect
      if (!error.config?.skipAuthRedirect) {
        window.location.href = '/login'
      }
    }
    return Promise.reject(error)
  }
)

export default api
