import { createRouter, createWebHistory, RouteRecordRaw } from 'vue-router'
import { useUserStore } from '@/stores/user'

const routes: RouteRecordRaw[] = [
  {
    path: '/login',
    name: 'Login',
    component: () => import('@/views/login/index.vue'),
    meta: { public: true }
  },
  {
    path: '/',
    component: () => import('@/views/layout/index.vue'),
    redirect: '/dashboard',
    children: [
      {
        path: 'dashboard',
        name: 'Dashboard',
        component: () => import('@/views/dashboard/index.vue'),
        meta: { title: '首页' }
      },
      {
        path: 'meeting/rooms',
        name: 'MeetingRooms',
        component: () => import('@/views/meeting/rooms/index.vue'),
        meta: { title: '会议室管理' }
      },
      {
        path: 'meeting/reservations',
        name: 'Reservations',
        component: () => import('@/views/meeting/reservations/index.vue'),
        meta: { title: '会议预定' }
      },
      {
        path: 'monitoring/cameras',
        name: 'Cameras',
        component: () => import('@/views/monitoring/cameras/index.vue'),
        meta: { title: '摄像头管理' }
      },
      {
        path: 'monitoring/live',
        name: 'LiveMonitoring',
        component: () => import('@/views/monitoring/live/index.vue'),
        meta: { title: '实时监控' }
      },
      {
        path: 'monitoring/violations',
        name: 'Violations',
        component: () => import('@/views/monitoring/violations/index.vue'),
        meta: { title: '违规事件' }
      },
      {
        path: 'training/plans',
        name: 'TrainingPlans',
        component: () => import('@/views/training/plans/index.vue'),
        meta: { title: '培训计划' }
      },
      {
        path: 'employee',
        name: 'Employee',
        component: () => import('@/views/employee/index.vue'),
        meta: { title: '员工档案' }
      },
      {
        path: 'certificate',
        name: 'Certificate',
        component: () => import('@/views/certificate/index.vue'),
        meta: { title: '证书管理' }
      }
    ]
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

router.beforeEach((to, from, next) => {
  const userStore = useUserStore()
  if (!to.meta.public && !userStore.isLoggedIn) {
    next('/login')
  } else {
    next()
  }
})

export default router
