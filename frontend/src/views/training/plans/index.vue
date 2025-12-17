<template>
  <div class="page-card">
    <div class="table-toolbar">
      <el-select v-model="statusFilter" placeholder="状态" clearable @change="loadData">
        <el-option label="草稿" value="draft" />
        <el-option label="进行中" value="ongoing" />
        <el-option label="已完成" value="completed" />
      </el-select>
      <el-button type="primary" @click="showDialog()">新增培训</el-button>
    </div>
    <el-table :data="list" v-loading="loading">
      <el-table-column prop="name" label="培训名称" />
      <el-table-column prop="start_time" label="开始时间" width="160" />
      <el-table-column prop="end_time" label="结束时间" width="160" />
      <el-table-column prop="location" label="地点" />
      <el-table-column prop="trainer_name" label="讲师" width="100" />
      <el-table-column prop="status" label="状态" width="100">
        <template #default="{ row }">
          <el-tag>{{ statusMap[row.status] || row.status }}</el-tag>
        </template>
      </el-table-column>
      <el-table-column label="操作" width="150">
        <template #default="{ row }">
          <el-button link type="primary" @click="showDialog(row)">编辑</el-button>
          <el-button link type="danger" @click="handleDelete(row)">删除</el-button>
        </template>
      </el-table-column>
    </el-table>
    <el-pagination v-model:current-page="page" :total="total" :page-size="20" @current-change="loadData" style="margin-top: 16px" />

    <el-dialog v-model="dialogVisible" :title="form.id ? '编辑培训' : '新增培训'" width="600px">
      <el-form :model="form" label-width="80px">
        <el-form-item label="名称"><el-input v-model="form.name" /></el-form-item>
        <el-form-item label="时间"><el-date-picker v-model="form.timeRange" type="datetimerange" /></el-form-item>
        <el-form-item label="地点"><el-input v-model="form.location" /></el-form-item>
        <el-form-item label="讲师"><el-input v-model="form.trainer_name" /></el-form-item>
        <el-form-item label="内容"><el-input v-model="form.content" type="textarea" rows="3" /></el-form-item>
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
const page = ref(1)
const total = ref(0)
const dialogVisible = ref(false)
const form = reactive<any>({})

const statusMap: Record<string, string> = { draft: '草稿', ongoing: '进行中', completed: '已完成' }

onMounted(() => loadData())

async function loadData() {
  loading.value = true
  try {
    const params: any = { page: page.value }
    if (statusFilter.value) params.status = statusFilter.value
    const res = await request.get('/training/plans', { params })
    list.value = res.data?.items || []
    total.value = res.data?.total || 0
  } finally {
    loading.value = false
  }
}

function showDialog(row?: any) {
  Object.assign(form, row || { name: '', location: '', trainer_name: '', content: '', timeRange: null })
  dialogVisible.value = true
}

async function handleSubmit() {
  const data = { ...form, start_time: form.timeRange?.[0], end_time: form.timeRange?.[1] }
  if (form.id) {
    await request.put(`/training/plans/${form.id}`, data)
  } else {
    await request.post('/training/plans', data)
  }
  ElMessage.success('保存成功')
  dialogVisible.value = false
  loadData()
}

async function handleDelete(row: any) {
  await ElMessageBox.confirm('确定删除该培训计划？', '提示')
  await request.delete(`/training/plans/${row.id}`)
  ElMessage.success('删除成功')
  loadData()
}
</script>
