import axios from 'axios'

const apiClient = axios.create({
  baseURL: '/api',
  headers: {
    'Content-Type': 'application/json'
  }
})

export interface ChatRequest {
  message: string
  user_id?: number
  conversation_id?: number
}

export interface ChatResponse {
  response: string
  intent: string
  conversation_id?: number
}

export const sendMessage = async (message: string, userId?: number, conversationId?: number): Promise<ChatResponse> => {
  const response = await apiClient.post('/chat', {
    message,
    user_id: userId,
    conversation_id: conversationId
  })
  return response.data
}

export const fetchHistory = async (userId?: number) => {
  const response = await apiClient.get('/chat/history', {
    params: { user_id: userId }
  })
  return response.data
}

export const fetchWorkflowHistory = async (limit: number = 20) => {
  const response = await apiClient.get('/workflow/history', {
    params: { limit }
  })
  return response.data
}

export const fetchLatestWorkflow = async () => {
  const response = await apiClient.get('/workflow/latest')
  return response.data
}
