<template>
  <div class="page-card">
    <div class="table-toolbar">
      <el-input v-model="keyword" placeholder="搜索会议室" style="width: 200px" @keyup.enter="loadData" />
      <el-button type="primary" @click="showDialog()">新增会议室</el-button>
    </div>
    <el-table :data="list" v-loading="loading">
      <el-table-column prop="name" label="名称" />
      <el-table-column prop="code" label="编码" />
      <el-table-column prop="location" label="位置" />
      <el-table-column prop="capacity" label="容量" width="80" />
      <el-table-column prop="is_active" label="状态" width="80">
        <template #default="{ row }">
          <el-tag :type="row.is_active ? 'success' : 'info'">{{ row.is_active ? '启用' : '禁用' }}</el-tag>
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

    <el-dialog v-model="dialogVisible" :title="form.id ? '编辑会议室' : '新增会议室'" width="500px">
      <el-form :model="form" label-width="80px">
        <el-form-item label="名称"><el-input v-model="form.name" /></el-form-item>
        <el-form-item label="编码"><el-input v-model="form.code" /></el-form-item>
        <el-form-item label="位置"><el-input v-model="form.location" /></el-form-item>
        <el-form-item label="容量"><el-input-number v-model="form.capacity" :min="1" /></el-form-item>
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
import { meetingRoomApi, MeetingRoom } from '@/api/meeting-rooms'

const list = ref<MeetingRoom[]>([])
const loading = ref(false)
const keyword = ref('')
const page = ref(1)
const total = ref(0)
const dialogVisible = ref(false)
const form = reactive<Partial<MeetingRoom>>({})

onMounted(() => loadData())

async function loadData() {
  loading.value = true
  try {
    const res = await meetingRoomApi.list({ page: page.value, keyword: keyword.value })
    list.value = res.data?.items || []
    total.value = res.data?.total || 0
  } finally {
    loading.value = false
  }
}

function showDialog(row?: MeetingRoom) {
  Object.assign(form, row || { name: '', code: '', location: '', capacity: 10 })
  dialogVisible.value = true
}

async function handleSubmit() {
  try {
    if (form.id) {
      await meetingRoomApi.update(form.id, form)
    } else {
      await meetingRoomApi.create(form)
    }
    ElMessage.success('保存成功')
    dialogVisible.value = false
    loadData()
  } catch (e) {}
}

async function handleDelete(row: MeetingRoom) {
  await ElMessageBox.confirm('确定删除该会议室？', '提示')
  await meetingRoomApi.delete(row.id)
  ElMessage.success('删除成功')
  loadData()
}
</script>
