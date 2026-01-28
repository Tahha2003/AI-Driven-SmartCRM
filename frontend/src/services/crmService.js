import api from './api'

export const crmService = {
  // Customers (trailing slash to avoid 307 redirect; redirects can drop Authorization)
  getCustomers: async () => {
    const response = await api.get('/api/customers/')
    return response.data
  },

  getCustomer: async (id) => {
    const response = await api.get(`/api/customers/${id}`)
    return response.data
  },

  createCustomer: async (customer) => {
    const response = await api.post('/api/customers/', customer)
    return response.data
  },

  updateCustomer: async (id, customer) => {
    const response = await api.put(`/api/customers/${id}`, customer)
    return response.data
  },

  deleteCustomer: async (id) => {
    const response = await api.delete(`/api/customers/${id}`)
    return response.data
  },

  // Leads (trailing slash to avoid 307 redirect)
  getLeads: async () => {
    const response = await api.get('/api/leads/')
    return response.data
  },

  createLead: async (lead) => {
    const response = await api.post('/api/leads/', lead)
    return response.data
  },

  updateLead: async (id, lead) => {
    const response = await api.put(`/api/leads/${id}`, lead)
    return response.data
  },

  deleteLead: async (id) => {
    const response = await api.delete(`/api/leads/${id}`)
    return response.data
  },

  convertLead: async (id) => {
    const response = await api.post(`/api/leads/${id}/convert`)
    return response.data
  },

  // Pipeline (trailing slash to avoid 307 redirect)
  getPipelineDeals: async () => {
    const response = await api.get('/api/pipeline/')
    return response.data
  },

  getDealsByStage: async (stage) => {
    const response = await api.get(`/api/pipeline/by-stage/${stage}`)
    return response.data
  },

  createPipelineDeal: async (deal) => {
    const response = await api.post('/api/pipeline/', deal)
    return response.data
  },

  updatePipelineDeal: async (id, deal) => {
    const response = await api.put(`/api/pipeline/${id}`, deal)
    return response.data
  },

  // Tasks (trailing slash to avoid 307 redirect)
  getTasks: async () => {
    const response = await api.get('/api/tasks/')
    return response.data
  },

  createTask: async (task) => {
    const response = await api.post('/api/tasks/', task)
    return response.data
  },

  updateTask: async (id, task) => {
    const response = await api.put(`/api/tasks/${id}`, task)
    return response.data
  },

  // Analytics (skipAuthRedirect so 401 shows Retry instead of redirect to login)
  getDashboardStats: async () => {
    const response = await api.get('/api/analytics/dashboard', { skipAuthRedirect: true })
    return response.data
  },

  getRevenueTrend: async (days = 30) => {
    const response = await api.get(`/api/analytics/revenue-trend?days=${days}`, { skipAuthRedirect: true })
    return response.data
  },

  // AI Services
  analyzeSentiment: async (text) => {
    const response = await api.post('/api/ai/sentiment', { text })
    return response.data
  },

  predictChurn: async (customerData) => {
    const response = await api.post('/api/ai/churn-prediction', { customer_data: customerData })
    return response.data
  },

  generateSalesContent: async (prompt, context = null) => {
    const response = await api.post('/api/ai/sales-assistant', { prompt, context })
    return response.data
  },
}
