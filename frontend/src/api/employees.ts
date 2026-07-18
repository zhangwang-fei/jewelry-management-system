import client from './client'

export interface EmployeeItem {
  id: number
  store_id: number
  name: string
  position: string
  grade: string
  avatar: string
  color: string
  monthly_sales: number
  conversion_rate: number
  attach_rate: number
  service_score: number
  product_knowledge: number
  sales_script: number
  customer_maint: number
  cross_sell: number
  avg_ticket: number
}

export interface EmployeeDetail extends EmployeeItem {
  radar: Record<string, number>
}

export async function getEmployees(storeId?: number): Promise<EmployeeItem[]> {
  const params: any = {}
  if (storeId) params.store_id = storeId
  const res = await client.get('/employees', { params })
  return res.data
}

export async function getEmployee(id: number): Promise<EmployeeDetail> {
  const res = await client.get(`/employees/${id}`)
  return res.data
}

export async function getEmployeeSales(id: number): Promise<{ labels: string[]; values: number[] }> {
  const res = await client.get(`/employees/${id}/sales`)
  return res.data
}

export async function getEmployeeCoachings(id: number) {
  const res = await client.get(`/employees/${id}/coachings`)
  return res.data
}

export async function createCoaching(empId: number, data: any) {
  const res = await client.post(`/employees/${empId}/coachings`, data)
  return res.data
}

export async function getAICoaching(empId: number): Promise<{ suggestion: string }> {
  const res = await client.post(`/employees/${empId}/ai-coach`)
  return res.data
}
