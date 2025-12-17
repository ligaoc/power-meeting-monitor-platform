<template>
  <div class="page-card">
    <div class="table-toolbar">
      <el-date-picker v-model="dateRange" type="daterange" start-placeholder="开始日期" end-placeholder="结束日期" @change="loadData" />
      <el-button type="primary" @click="showDialog()">新增预定</el-button>
    </div>
    <el-table :data="list" v-loading="loading">
      <el-table-column prop="title" label="会议主题" />
      <el-table-column prop="meeting_room_id" label="会议室" />
      <el-table-column prop="start_time" label="开始时间" width="160" />
      <el-table-column prop="end_time" label="结束时间" width="160" />
      <el-table-column prop="status" label="状态" width="100">
        <template #default="{ row }">
          <el-tag :type="row.status === 'confirmed' ? 'success' : 'info'">{{ row.status }}</el-tag>
        </template>
      </el-table-column>
      <el-table-column label="操作" width="150">
        <template #default="{ row }">
          <el-button link type="primary" @click="showDialog(row)">编辑</el-button>
          <el-button link type="danger" @click="handleCancel(row)">取消</el-button>
        </template>
      </el-table-column>
    </el-table>
    <el-pagination v-model:current-page="page" :total="total" :page-size="20" @current-change="loadData" style="margin-top: 16px" />

    <el-dialog v-model="dialogVisible" :title="form.id ? '编辑预定' : '新增预定'" width="500px">
      <el-form :model="form" label-width="80px">
        <el-form-item label="主题"><el-input v-model="form.title" /></el-form-item>
        <el-form-item label="会议室"><el-select v-model="form.meeting_room_id" placeholder="选择会议室"><el-option v-for="r in rooms" :key="r.id" :label="r.name" :value="r.id" /></el-select></el-form-item>
        <el-form-item label="时间"><el-date-picker v-model="form.timeRange" type="datetimerange" /></el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleSubmit">确定</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, reactive } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import request from '@/api/index'
import { meetingRoomApi } from '@/api/meeting-rooms'

const list = ref<any[]>([])
const rooms = ref<any[]>([])
const loading = ref(false)
const dateRange = ref<[Date, Date] | null>(null)
const page = ref(1)
const total = ref(0)
const dialogVisible = ref(false)
const form = reactive<any>({})

onMounted(async () => {
  loadData()
  const res = await meetingRoomApi.list({ page_size: 100 })
  rooms.value = res.data?.items || []
})

async function loadData() {
  loading.value = true
  try {
    const params: any = { page: page.value }
    if (dateRange.value) {
      params.start_date = dateRange.value[0].toISOString().split('T')[0]
      params.end_date = dateRange.value[1].toISOString().split('T')[0]
    }
    const res = await request.get('/reservations', { params })
    list.value = res.data?.items || []
    total.value = res.data?.total || 0
  } finally {
    loading.value = false
  }
}

function showDialog(row?: any) {
  Object.assign(form, row || { title: '', meeting_room_id: '', timeRange: null })
  dialogVisible.value = true
}

async function handleSubmit() {
  const data = {
    ...form,
    start_time: form.timeRange?.[0],
    end_time: form.timeRange?.[1]
  }
  if (form.id) {
    await request.put(`/reservations/${form.id}`, data)
  } else {
    await request.post('/reservations', data)
  }
  ElMessage.success('保存成功')
  dialogVisible.value = false
  loadData()
}

async function handleCancel(row: any) {
  await ElMessageBox.confirm('确定取消该预定？', '提示')
  await request.post(`/reservations/${row.id}/cancel`)
  ElMessage.success('已取消')
  loadData()
}
</script>
