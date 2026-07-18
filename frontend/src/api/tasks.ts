import client from './client'

export interface TaskItem {
  id: number
  store_id: number
  title: string
  description: string
  category: string
  period: string
  deadline: string
  status: string
  requires_photo: boolean
  category_icon: string
  assigned_to: number | null
  completed_at: string | null
  photo_url: string | null
  ai_score: number | null
}

export async function getTasks(period?: string, status?: string): Promise<{ tasks: TaskItem[]; total: number }> {
  const params: any = {}
  if (period && period !== 'all') params.period = period
  if (status) params.status = status
  const res = await client.get('/tasks', { params })
  return res.data
}

export async function executeTask(taskId: number, note?: string, photo?: File) {
  const form = new FormData()
  if (note) form.append('note', note)
  if (photo) form.append('photo', photo)
  const res = await client.post(`/tasks/${taskId}/execute`, form, {
    headers: { 'Content-Type': 'multipart/form-data' },
  })
  return res.data
}

export async function completeTask(taskId: number) {
  const res = await client.post(`/tasks/${taskId}/complete`)
  return res.data
}
