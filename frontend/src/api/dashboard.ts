import client from './client'

export interface DashboardOverview {
  task_completion_rate: number
  store_score: number
  today_sales: number
  pending_alerts: number
  store_rank: number
  total_stores: number
}

export interface DashboardCharts {
  trend_labels: string[]
  trend_people: number[]
  trend_goods: number[]
  trend_scene: number[]
  staff_labels: string[]
  staff_sales: number[]
}

export async function getDashboardOverview(): Promise<DashboardOverview> {
  const res = await client.get('/dashboard/overview')
  return res.data
}

export async function getDashboardCharts(): Promise<DashboardCharts> {
  const res = await client.get('/dashboard/chart-data')
  return res.data
}
