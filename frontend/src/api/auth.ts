import client from './client'

export interface LoginRequest {
  username: string
  password: string
}

export interface UserInfo {
  id: number
  username: string
  name: string
  avatar: string
  role: string
  store_id: number | null
  store_name: string | null
}

export interface LoginResponse {
  access_token: string
  token_type: string
  user: UserInfo
}

export async function login(data: LoginRequest): Promise<LoginResponse> {
  const res = await client.post('/auth/login', data)
  return res.data
}

export async function getMe(): Promise<UserInfo> {
  const res = await client.get('/auth/me')
  return res.data
}
