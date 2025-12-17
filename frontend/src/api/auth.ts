import request from './index'

export interface LoginParams {
  email: string
  password: string
}

export interface LoginResult {
  access_token: string
  refresh_token: string
  token_type: string
  expires_in: number
  user: {
    id: string
    email: string
    username: string
  }
}

export const authApi = {
  login(data: LoginParams) {
    return request.post<any, { data: LoginResult }>('/auth/login', data)
  },

  logout() {
    return request.post('/auth/logout')
  },

  refreshToken(refreshToken: string) {
    return request.post('/auth/refresh', { refresh_token: refreshToken })
  },

  getCurrentUser() {
    return request.get('/auth/me')
  }
}
