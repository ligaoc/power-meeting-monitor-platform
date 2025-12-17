<template>
  <div class="page-card">
    <div class="table-toolbar">
      <el-input v-model="keyword" placeholder="搜索证书" style="width: 200px" @keyup.enter="loadData" />
      <el-button type="primary" @click="showDialog()">新增证书</el-button>
    </div>
    <el-table :data="list" v-loading="loading">
      <el-table-column prop="name" label="证书名称" />
      <el-table-column prop="cert_number" label="证书编号" />
      <el-table-column prop="issuing_authority" label="发证机构" />
      <el-table-column prop="issue_date" label="发证日期" width="120" />
      <el-table-column prop="expiry_date" label="到期日期" width="120" />
      <el-table-column prop="status" label="状态" width="100">
        <template #default="{ row }">
          <el-tag :type="row.status === 'valid' ? 'success' : 'danger'">{{ row.status === 'valid' ? '有效' : '已过期' }}</el-tag>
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

    <el-dialog v-model="dialogVisible" :title="form.id ? '编辑证书' : '新增证书'" width="500px">
      <el-form :model="form" label-width="80px">
        <el-form-item label="名称"><el-input v-model="form.name" /></el-form-item>
        <el-form-item label="编号"><el-input v-model="form.cert_number" /></el-form-item>
        <el-form-item label="发证机构"><el-input v-model="form.issuing_authority" /></el-form-item>
        <el-form-item label="发证日期"><el-date-picker v-model="form.issue_date" type="date" /></el-form-item>
        <el-form-item label="到期日期"><el-date-picker v-model="form.expiry_date" type="date" /></el-form-item>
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
    const res = await request.get('/certificates', { params: { page: page.value } })
    list.value = res.data?.items || []
    total.value = res.data?.total || 0
  } finally {
    loading.value = false
  }
}

function showDialog(row?: any) {
  Object.assign(form, row || { name: '', cert_number: '', issuing_authority: '', issue_date: null, expiry_date: null })
  dialogVisible.value = true
}

async function handleSubmit() {
  if (form.id) {
    await request.put(`/certificates/${form.id}`, form)
  } else {
    await request.post('/certificates', form)
  }
  ElMessage.success('保存成功')
  dialogVisible.value = false
  loadData()
}

async function handleDelete(row: any) {
  await ElMessageBox.confirm('确定删除该证书？', '提示')
  await request.delete(`/certificates/${row.id}`)
  ElMessage.success('删除成功')
  loadData()
}
</script>
