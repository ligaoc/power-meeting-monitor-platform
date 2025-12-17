<template>
  <div class="page-card">
    <div class="table-toolbar">
      <el-select v-model="typeFilter" placeholder="违规类型" clearable @change="loadData">
        <el-option label="玩手机" value="phone_usage" />
        <el-option label="睡觉" value="sleeping" />
        <el-option label="其他" value="other" />
      </el-select>
      <el-select v-model="statusFilter" placeholder="状态" clearable @change="loadData">
        <el-option label="待处理" value="pending" />
        <el-option label="已处理" value="processed" />
        <el-option label="已忽略" value="dismissed" />
      </el-select>
      <el-date-picker v-model="dateRange" type="daterange" @change="loadData" />
    </div>
    <el-table :data="list" v-loading="loading">
      <el-table-column prop="captured_at" label="时间" width="160" />
      <el-table-column prop="violation_type" label="类型" width="100">
        <template #default="{ row }">
          <el-tag>{{ typeMap[row.violation_type] || row.violation_type }}</el-tag>
        </template>
      </el-table-column>
      <el-table-column prop="meeting_room_id" label="会议室" />
      <el-table-column label="抓拍图片" width="120">
        <template #default="{ row }">
          <el-image :src="row.image_url" style="width: 80px; height: 60px" fit="cover" :preview-src-list="[row.image_url]" />
        </template>
      </el-table-column>
      <el-table-column prop="status" label="状态" width="100">
        <template #default="{ row }">
          <el-tag :type="statusType[row.status]">{{ statusMap[row.status] }}</el-tag>
        </template>
      </el-table-column>
      <el-table-column label="操作" width="150">
        <template #default="{ row }">
          <el-button v-if="row.status === 'pending'" link type="primary" @click="handleProcess(row, 'processed')">处理</el-button>
          <el-button v-if="row.status === 'pending'" link @click="handleProcess(row, 'dismissed')">忽略</el-button>
        </template>
      </el-table-column>
    </el-table>
    <el-pagination v-model:current-page="page" :total="total" :page-size="20" @current-change="loadData" style="margin-top: 16px" />
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { ElMessage } from 'element-plus'
import request from '@/api/index'

const list = ref<any[]>([])
const loading = ref(false)
const typeFilter = ref('')
const statusFilter = ref('')
const dateRange = ref<[Date, Date] | null>(null)
const page = ref(1)
const total = ref(0)

const typeMap: Record<string, string> = { phone_usage: '玩手机', sleeping: '睡觉', other: '其他' }
const statusMap: Record<string, string> = { pending: '待处理', processed: '已处理', dismissed: '已忽略' }
const statusType: Record<string, string> = { pending: 'warning', processed: 'success', dismissed: 'info' }

onMounted(() => loadData())

async function loadData() {
  loading.value = true
  try {
    const params: any = { page: page.value }
    if (typeFilter.value) params.violation_type = typeFilter.value
    if (statusFilter.value) params.status = statusFilter.value
    if (dateRange.value) {
      params.start_date = dateRange.value[0].toISOString().split('T')[0]
      params.end_date = dateRange.value[1].toISOString().split('T')[0]
    }
    const res = await request.get('/violations', { params })
    list.value = res.data?.items || []
    total.value = res.data?.total || 0
  } finally {
    loading.value = false
  }
}

async function handleProcess(row: any, status: string) {
  await request.post(`/violations/${row.id}/process`, { status })
  ElMessage.success('操作成功')
  loadData()
}
</script>
