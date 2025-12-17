<template>
  <div class="page-card">
    <div class="table-toolbar">
      <el-select v-model="statusFilter" placeholder="状态筛选" clearable @change="loadData">
        <el-option label="在线" value="online" />
        <el-option label="离线" value="offline" />
      </el-select>
      <el-button type="primary" @click="showDialog()">新增摄像头</el-button>
    </div>
    <el-table :data="list" v-loading="loading">
      <el-table-column prop="name" label="名称" />
      <el-table-column prop="code" label="编码" />
      <el-table-column prop="stream_url" label="流地址" show-overflow-tooltip />
      <el-table-column prop="status" label="状态" width="100">
        <template #default="{ row }">
          <el-tag :type="row.status === 'online' ? 'success' : 'danger'">{{ row.status }}</el-tag>
        </template>
      </el-table-column>
      <el-table-column label="操作" width="200">
        <template #default="{ row }">
          <el-button link type="primary" @click="testConnection(row)">测试</el-button>
          <el-button link type="primary" @click="showDialog(row)">编辑</el-button>
          <el-button link type="danger" @click="handleDelete(row)">删除</el-button>
        </template>
      </el-table-column>
    </el-table>

    <el-dialog v-model="dialogVisible" :title="form.id ? '编辑摄像头' : '新增摄像头'" width="500px">
      <el-form :model="form" label-width="80px">
        <el-form-item label="名称"><el-input v-model="form.name" /></el-form-item>
        <el-form-item label="编码"><el-input v-model="form.code" /></el-form-item>
        <el-form-item label="流地址"><el-input v-model="form.stream_url" placeholder="rtsp://..." /></el-form-item>
        <el-form-item label="分辨率"><el-input v-model="form.resolution" placeholder="1920x1080" /></el-form-item>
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

const list = ref<any[]>([])
const loading = ref(false)
const statusFilter = ref('')
const dialogVisible = ref(false)
const form = reactive<any>({})

onMounted(() => loadData())

async function loadData() {
  loading.value = true
  try {
    const params: any = {}
    if (statusFilter.value) params.status = statusFilter.value
    const res = await request.get('/cameras', { params })
    list.value = res.data?.items || []
  } finally {
    loading.value = false
  }
}

function showDialog(row?: any) {
  Object.assign(form, row || { name: '', code: '', stream_url: '', resolution: '' })
  dialogVisible.value = true
}

async function handleSubmit() {
  if (form.id) {
    await request.put(`/cameras/${form.id}`, form)
  } else {
    await request.post('/cameras', form)
  }
  ElMessage.success('保存成功')
  dialogVisible.value = false
  loadData()
}

async function handleDelete(row: any) {
  await ElMessageBox.confirm('确定删除该摄像头？', '提示')
  await request.delete(`/cameras/${row.id}`)
  ElMessage.success('删除成功')
  loadData()
}

async function testConnection(row: any) {
  const res = await request.post(`/cameras/${row.id}/test`)
  if (res.data?.connected) {
    ElMessage.success('连接成功')
  } else {
    ElMessage.error('连接失败: ' + (res.data?.error || '未知错误'))
  }
  loadData()
}
</script>
