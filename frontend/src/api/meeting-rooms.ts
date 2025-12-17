import request from './index'

export interface MeetingRoom {
  id: string
  name: string
  code: string
  location: string
  floor?: string
  capacity: number
  is_active: boolean
  cameras?: any[]
}

export interface MeetingRoomParams {
  page?: number
  page_size?: number
  keyword?: string
  department_id?: string
  is_active?: boolean
}

export const meetingRoomApi = {
  list(params: MeetingRoomParams = {}) {
    return request.get('/meeting-rooms', { params })
  },

  get(id: string) {
    return request.get(`/meeting-rooms/${id}`)
  },

  create(data: Partial<MeetingRoom>) {
    return request.post('/meeting-rooms', data)
  },

  update(id: string, data: Partial<MeetingRoom>) {
    return request.put(`/meeting-rooms/${id}`, data)
  },

  delete(id: string) {
    return request.delete(`/meeting-rooms/${id}`)
  },

  associateCamera(roomId: string, cameraId: string) {
    return request.post(`/meeting-rooms/${roomId}/cameras/${cameraId}`)
  }
}
