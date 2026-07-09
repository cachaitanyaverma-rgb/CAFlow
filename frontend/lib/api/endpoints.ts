import api from './client'

export const authAPI = {
  register: (data: any) => api.post('/api/v1/auth/register', data),
  login: (data: any) => api.post('/api/v1/auth/login', data),
  getCurrentUser: () => api.get('/api/v1/auth/me'),
}

export const clientsAPI = {
  list: (params?: any) => api.get('/api/v1/clients', { params }),
  get: (id: number) => api.get(`/api/v1/clients/${id}`),
  create: (data: any) => api.post('/api/v1/clients', data),
  update: (id: number, data: any) => api.put(`/api/v1/clients/${id}`, data),
  delete: (id: number) => api.delete(`/api/v1/clients/${id}`),
}

export const engagementsAPI = {
  list: (params?: any) => api.get('/api/v1/engagements', { params }),
  get: (id: number) => api.get(`/api/v1/engagements/${id}`),
  create: (data: any) => api.post('/api/v1/engagements', data),
  update: (id: number, data: any) => api.put(`/api/v1/engagements/${id}`, data),
}

export const documentsAPI = {
  list: (params?: any) => api.get('/api/v1/documents', { params }),
  upload: (data: FormData) => api.post('/api/v1/documents/upload', data),
}

export const requirementsAPI = {
  list: (params?: any) => api.get('/api/v1/requirements', { params }),
  generate: (data: any) => api.post('/api/v1/requirements/generate', data),
}

export const queriesAPI = {
  list: (params?: any) => api.get('/api/v1/queries', { params }),
  create: (data: any) => api.post('/api/v1/queries', data),
}

export const tasksAPI = {
  list: (params?: any) => api.get('/api/v1/tasks', { params }),
  create: (data: any) => api.post('/api/v1/tasks', data),
}

export const dashboardAPI = {
  getStats: () => api.get('/api/v1/dashboard'),
}

export const aiAPI = {
  generateLR: (data: any) => api.post('/api/v1/ai/generate-lr', data),
  analyzeDocument: (data: FormData) => api.post('/api/v1/ai/analyze-document', data),
  auditLedger: (data: any) => api.post('/api/v1/ai/audit-ledger', data),
}