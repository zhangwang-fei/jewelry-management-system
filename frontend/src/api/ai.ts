import client from './client'

export async function getQuickQuestions(): Promise<string[]> {
  const res = await client.get('/ai/quick-questions')
  return res.data
}

export async function aiChat(question: string): Promise<{ answer: string }> {
  const res = await client.post('/ai/chat', { question })
  return res.data
}

export async function getAISuggestions() {
  const res = await client.get('/ai/suggestions')
  return res.data
}

export async function adoptSuggestion(id: number) {
  const res = await client.post(`/ai/suggestions/${id}/adopt`)
  return res.data
}
