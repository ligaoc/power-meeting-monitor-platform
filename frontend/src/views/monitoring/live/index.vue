<template>
  <div class="live-monitoring">
    <div class="toolbar">
      <el-select v-model="selectedRoom" placeholder="选择会议室" @change="loadCameras">
        <el-option v-for="r in rooms" :key="r.id" :label="r.name" :value="r.id" />
      </el-select>
      <el-button type="primary" @click="startAllDetection">启动检测</el-button>
      <el-button @click="stopAllDetection">停止检测</el-button>
    </div>
    <div class="video-grid">
      <div v-for="camera in cameras" :key="camera.id" class="video-item">
        <div class="video-header">
          <span>{{ camera.name }}</span>
          <el-tag :type="camera.status === 'online' ? 'success' : 'danger'" size="small">{{ camera.status }}</el-tag>
        </div>
        <div class="video-container">
          <img v-if="camera.status === 'online'" :src="`/api/v1/monitoring/stream/${camera.id}`" alt="视频流" />
          <div v-else class="offline-placeholder">
            <el-icon size="48"><VideoCamera /></el-icon>
            <span>摄像头离线</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import request from '@/api/index'
import { meetingRoomApi } from '@/api/meeting-rooms'

const rooms = ref<any[]>([])
const cameras = ref<any[]>([])
const selectedRoom = ref('')

onMounted(async () => {
  const res = await meetingRoomApi.list({ page_size: 100 })
  rooms.value = res.data?.items || []
})

async function loadCameras() {
  if (!selectedRoom.value) return
  const res = await request.get('/cameras', { params: { room_id: selectedRoom.value } })
  cameras.value = res.data?.items || []
}

async function startAllDetection() {
  for (const camera of cameras.value) {
    await request.post(`/monitoring/detection/start/${camera.id}`)
  }
  ElMessage.success('检测已启动')
}

async function stopAllDetection() {
  for (const camera of cameras.value) {
    await request.post(`/monitoring/detection/stop/${camera.id}`)
  }
  ElMessage.success('检测已停止')
}
</script>

<style scoped lang="scss">
.live-monitoring {
  .toolbar {
    display: flex;
    gap: 16px;
    margin-bottom: 20px;
  }
  .video-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 16px;
  }
  .video-item {
    background: #fff;
    border-radius: 8px;
    overflow: hidden;
  }
  .video-header {
    padding: 12px;
    display: flex;
    justify-content: space-between;
    border-bottom: 1px solid #eee;
  }
  .video-container {
    height: 200px;
    display: flex;
    align-items: center;
    justify-content: center;
    background: #000;
    img { max-width: 100%; max-height: 100%; }
  }
  .offline-placeholder {
    color: #666;
    text-align: center;
  }
}
</style>
