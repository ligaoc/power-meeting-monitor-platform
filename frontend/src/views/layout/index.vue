<template>
  <div class="layout-container">
    <aside class="layout-sidebar">
      <div class="logo">会议监控平台</div>
      <el-menu :default-active="route.path" router background-color="#304156" text-color="#bfcbd9" active-text-color="#409EFF">
        <el-menu-item index="/dashboard">
          <el-icon><DataBoard /></el-icon>
          <span>首页</span>
        </el-menu-item>
        <el-sub-menu index="meeting">
          <template #title>
            <el-icon><OfficeBuilding /></el-icon>
            <span>会议管理</span>
          </template>
          <el-menu-item index="/meeting/rooms">会议室管理</el-menu-item>
          <el-menu-item index="/meeting/reservations">会议预定</el-menu-item>
        </el-sub-menu>
        <el-sub-menu index="monitoring">
          <template #title>
            <el-icon><VideoCamera /></el-icon>
            <span>AI监控</span>
          </template>
          <el-menu-item index="/monitoring/cameras">摄像头管理</el-menu-item>
          <el-menu-item index="/monitoring/live">实时监控</el-menu-item>
          <el-menu-item index="/monitoring/violations">违规事件</el-menu-item>
        </el-sub-menu>
        <el-menu-item index="/training/plans">
          <el-icon><Reading /></el-icon>
          <span>培训管理</span>
        </el-menu-item>
        <el-menu-item index="/employee">
          <el-icon><User /></el-icon>
          <span>员工档案</span>
        </el-menu-item>
        <el-menu-item index="/certificate">
          <el-icon><Document /></el-icon>
          <span>证书管理</span>
        </el-menu-item>
      </el-menu>
    </aside>
    <main class="layout-main">
      <header class="layout-header">
        <span>{{ route.meta.title }}</span>
        <div class="header-right">
          <span>{{ userStore.userInfo?.username }}</span>
          <el-button link @click="handleLogout">退出</el-button>
        </div>
      </header>
      <div class="layout-content">
        <router-view />
      </div>
    </main>
  </div>
</template>

<script setup lang="ts">
import { useRoute, useRouter } from 'vue-router'
import { useUserStore } from '@/stores/user'

const route = useRoute()
const router = useRouter()
const userStore = useUserStore()

function handleLogout() {
  userStore.logout()
  router.push('/login')
}
</script>

<style scoped lang="scss">
.logo {
  height: 60px;
  line-height: 60px;
  text-align: center;
  color: #fff;
  font-size: 18px;
  font-weight: bold;
}
.header-right {
  margin-left: auto;
  display: flex;
  align-items: center;
  gap: 16px;
}
</style>
