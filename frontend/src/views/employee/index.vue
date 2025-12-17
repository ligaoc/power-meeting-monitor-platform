<template>
  <div class="page-card">
    <div class="table-toolbar">
      <el-input v-model="keyword" placeholder="搜索员工" style="width: 200px" @keyup.enter="loadData" />
      <el-button type="primary" @click="showDialog()">新增员工</el-button>
    </div>
    <el-table :data="list" v-loading="loading">
      <el-table-column prop="employee_no" label="工号" width="100" />
      <el-table-column prop="name" label="姓名" width="100" />
      <el-table-column prop="gender" label="性别" width="60">
        <template #default="{ row }">{{ row.gender === 'male' ? '男' : '女' }}</template>
      </el-table-column>
      <el-table-column prop="department_id" label="部门" />
      <el-table-column prop="position" label="职位" />
      <el-table-column prop="phone" label="电话" />
      <el-table-column label="操作" width="150">
        <template #default="{ row }">
          <el-button link type="primary" @click="showDialog(row)">编辑</el-button>
          <el-button link type="danger" @click="handleDelete(row)">删除</el-button>
        </template>
      </el-table-column>
    </el-table>
    <el-pagination v-model:current-page="page" :total="total" :page-size="20" @current-change="loadData" style="margin-top: 16px" />

    <el-dialog v-model="dialogVisible" :title="form.id ? '编辑员工' : '新增员工'" width="600px">
      <el-form :model="form" label-width="80px">
        <el-row :gutter="20">
          <el-col :span="12"><el-form-item label="姓名"><el-input v-model="form.name" /></el-form-item></el-col>
          <el-col :span="12"><el-form-item label="工号"><el-input v-model="form.employee_no" /></el-form-item></el-col>
        </el-row>
        <el-row :gutter="20">
          <el-col :span="12"><el-form-item label="性别"><el-radio-group v-model="form.gender"><el-radio value="male">男</el-radio><el-radio value="female">女</el-radio></el-radio-group></el-form-item></el-col>
          <el-col :span="12"><el-form-item label="电话"><el-input v-model="form.phone" /></el-form-item></el-col>
        </el-row>
        <el-row :gutter="20">
          <el-col :span="12"><el-form-item label="职位"><el-input v-model="form.position" /></el-form-item></el-col>
          <el-col :span="12"><el-form-item label="邮箱"><el-input v-model="form.email" /></el-form-item></el-col>
        </el-row>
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
const keyword = ref('')
const page = ref(1)
const total = ref(0)
const dialogVisible = ref(false)
const form = reactive<any>({})

onMounted(() => loadData())

async function loadData() {
  loading.value = true
  try {
    const params: any = { page: page.value }
    if (keyword.value) params.keyword = keyword.value
    const res = await request.get('/employees', { params })
    list.value = res.data?.items || []
    total.value = res.data?.total || 0
  } finally {
    loading.value = false
  }
}

function showDialog(row?: any) {
  Object.assign(form, row || { name: '', employee_no: '', gender: 'male', phone: '', position: '', email: '' })
  dialogVisible.value = true
}

async function handleSubmit() {
  if (form.id) {
    await request.put(`/employees/${form.id}`, form)
  } else {
    await request.post('/employees', form)
  }
  ElMessage.success('保存成功')
  dialogVisible.value = false
  loadData()
}

async function handleDelete(row: any) {
  await ElMessageBox.confirm('确定删除该员工？', '提示')
  await request.delete(`/employees/${row.id}`)
  ElMessage.success('删除成功')
  loadData()
}
</script>
