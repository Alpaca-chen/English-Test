<template>
  <div class="word-management">
    <!-- 页面头部 -->
    <div class="page-header">
      <h1>词书管理</h1>
      <div class="header-actions">
        <el-button :icon="Refresh">数据刷新</el-button>
        <el-button :icon="Download">数据导出</el-button>
      </div>
    </div>
    

    
    <!-- 词库表格 -->
    <div class="table-container">
      <el-table :data="words" style="width: 100%">
        <el-table-column prop="id" label="词库ID" width="120" />
        
        <el-table-column prop="word" label="词汇" />
        
        <el-table-column prop="usageCount" label="使用次数" width="120" />
        
        <el-table-column prop="createTime" label="创建时间" width="150" />
        
        <el-table-column label="状态" width="100">
          <template #default="scope">
            <el-tag :type="scope.row.status === '启用' ? 'success' : 'danger'">
              {{ scope.row.status }}
            </el-tag>
          </template>
        </el-table-column>
        
        <el-table-column label="操作" width="200">
          <template #default="scope">
            <el-button 
              type="primary" 
              size="small"
              @click="handleEditWord(scope.row)"
            >
              编辑
            </el-button>
            <el-button 
              type="danger" 
              size="small"
              @click="handleDeleteWord(scope.row)"
            >
              删除
            </el-button>
          </template>
        </el-table-column>
      </el-table>
      
      <!-- 分页 -->
      <div class="pagination">
        <el-pagination
          v-model:current-page="currentPage"
          :page-size="pageSize"
          :total="totalWords"
          layout="prev, pager, next"
          @current-change="handlePageChange"
        />
      </div>
    </div>
    
    <!-- 编辑对话框 -->
    <el-dialog
      v-model="editDialogVisible"
      title="编辑词汇"
      width="500px"
    >
      <el-form :model="editForm" label-width="80px">
        <el-form-item label="词汇">
          <el-input v-model="editForm.word" />
        </el-form-item>
        <el-form-item label="状态">
          <el-select v-model="editForm.status" style="width: 100%">
            <el-option label="启用" value="启用" />
            <el-option label="禁用" value="禁用" />
          </el-select>
        </el-form-item>
      </el-form>
      
      <template #footer>
        <el-button @click="editDialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleSaveEdit">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { Refresh, Download } from '@element-plus/icons-vue'
import { ElMessage, ElMessageBox } from 'element-plus'

const currentPage = ref(1)
const pageSize = ref(10)
const editDialogVisible = ref(false)
const editForm = ref({
  id: '',
  word: '',
  status: ''
})

// 模拟词库数据
const words = ref([
  {
    id: 'W001',
    word: 'Hello',
    usageCount: 1250,
    createTime: '2025/01/15',
    status: '启用'
  },
  {
    id: 'W002',
    word: 'World',
    usageCount: 980,
    createTime: '2025/01/16',
    status: '启用'
  },
  {
    id: 'W003',
    word: 'JavaScript',
    usageCount: 756,
    createTime: '2025/01/17',
    status: '启用'
  },
  {
    id: 'W004',
    word: 'Vue',
    usageCount: 642,
    createTime: '2025/01/18',
    status: '启用'
  },
  {
    id: 'W005',
    word: 'React',
    usageCount: 589,
    createTime: '2025/01/19',
    status: '禁用'
  }
])

const totalWords = ref(words.value.length)

const handlePageChange = (page) => {
  currentPage.value = page
}

const handleEditWord = (word) => {
  editForm.value = { ...word }
  editDialogVisible.value = true
}

const handleSaveEdit = () => {
  const index = words.value.findIndex(w => w.id === editForm.value.id)
  if (index > -1) {
    words.value[index] = { ...editForm.value }
  }
  editDialogVisible.value = false
  ElMessage.success('保存成功')
}

const handleDeleteWord = async (word) => {
  try {
    await ElMessageBox.confirm(
      `确定要删除词汇 "${word.word}" 吗？`,
      '确认删除',
      {
        confirmButtonText: '确定',
        cancelButtonText: '取消',
        type: 'warning',
      }
    )
    
    const index = words.value.findIndex(w => w.id === word.id)
    if (index > -1) {
      words.value.splice(index, 1)
      totalWords.value = words.value.length // 更新总数
    }
    
    ElMessage.success('删除成功')
  } catch {
    ElMessage.info('已取消删除')
  }
}
</script>

<style scoped>
.word-management {
  padding: 24px;
}

.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 24px;
}

.page-header h1 {
  font-size: 24px;
  color: #333;
  margin: 0;
}

.header-actions {
  display: flex;
  gap: 12px;
}

.table-container {
  background: white;
  border-radius: 8px;
  padding: 20px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}

.pagination {
  display: flex;
  justify-content: center;
  margin-top: 20px;
}

.el-table {
  border-radius: 8px;
  overflow: hidden;
}

.el-table :deep(.el-table__header) {
  background-color: #f8f9fa;
}

.el-table :deep(.el-table__row:hover) {
  background-color: #f5f7fa;
}
</style>