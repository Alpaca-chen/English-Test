<template>
  <div class="user-management">
    <!-- 页面头部 -->
    <div class="page-header">
      <h1>用户管理</h1>
      <div class="header-actions">
        <el-button :icon="Refresh">数据刷新</el-button>
        <el-button :icon="Download">数据导出</el-button>
      </div>
    </div>
    
    <!-- 搜索和筛选 -->
    <div class="search-section">
      <div class="search-bar">
        <el-input
          v-model="searchKeyword"
          placeholder="搜索用户"
          :prefix-icon="Search"
          style="width: 300px"
        />
      </div>
      
      <div class="filter-section">
        <el-select v-model="userFilter" placeholder="全部用户" style="width: 120px">
          <el-option label="全部用户" value="all" />
          <el-option label="活跃用户" value="active" />
          <el-option label="禁用用户" value="disabled" />
        </el-select>
      </div>
    </div>
    
    <!-- 用户表格 -->
    <div class="table-container">
      <el-table :data="filteredUsers" style="width: 100%">
        <el-table-column prop="id" label="用户ID" width="120" />
        
        <el-table-column label="头像" width="80">
          <template #default="scope">
            <el-avatar :src="scope.row.avatar" :size="40" />
          </template>
        </el-table-column>
        
        <el-table-column prop="nickname" label="昵称" />
        
        <el-table-column prop="registerTime" label="注册时间" />
        
        <el-table-column label="账户状态" width="100">
          <template #default="scope">
            <el-tag :type="scope.row.status === '在线' ? 'success' : 'info'">
              {{ scope.row.status }}
            </el-tag>
          </template>
        </el-table-column>
        
        <el-table-column label="操作" width="120">
          <template #default="scope">
            <el-button 
              type="danger" 
              size="small"
              @click="handleDeleteUser(scope.row)"
            >
              删除用户
            </el-button>
          </template>
        </el-table-column>
      </el-table>
      
      <!-- 分页 -->
      <div class="pagination">
        <el-pagination
          v-model:current-page="currentPage"
          :page-size="pageSize"
          :total="totalUsers"
          layout="prev, pager, next"
          @current-change="handlePageChange"
        />
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed } from 'vue'
import { Refresh, Download, Search } from '@element-plus/icons-vue'
import { ElMessage, ElMessageBox } from 'element-plus'

const searchKeyword = ref('')
const userFilter = ref('all')
const currentPage = ref(1)
const pageSize = ref(10)

// 模拟用户数据
const users = ref([
  {
    id: '11254763G',
    avatar: 'https://cube.elemecdn.com/0/88/03b0d39583f48206768a7534e55bcpng.png',
    nickname: '期待着的注册人',
    registerTime: '2025/11/25',
    status: '在线'
  },
  {
    id: '11254763G',
    avatar: 'https://cube.elemecdn.com/0/88/03b0d39583f48206768a7534e55bcpng.png',
    nickname: '审核',
    registerTime: '2025/11/25',
    status: '在线'
  },
  {
    id: '11254763G',
    avatar: 'https://cube.elemecdn.com/0/88/03b0d39583f48206768a7534e55bcpng.png',
    nickname: '审核',
    registerTime: '2025/11/25',
    status: '在线'
  },
  {
    id: '11254763G',
    avatar: 'https://cube.elemecdn.com/0/88/03b0d39583f48206768a7534e55bcpng.png',
    nickname: '审核',
    registerTime: '2025/11/25',
    status: '在线'
  },
  {
    id: '11254763G',
    avatar: 'https://cube.elemecdn.com/0/88/03b0d39583f48206768a7534e55bcpng.png',
    nickname: '审核',
    registerTime: '2025/11/25',
    status: '在线'
  },
  {
    id: '11254763G',
    avatar: 'https://cube.elemecdn.com/0/88/03b0d39583f48206768a7534e55bcpng.png',
    nickname: '审核',
    registerTime: '2025/11/25',
    status: '在线'
  },
  {
    id: '11254763G',
    avatar: 'https://cube.elemecdn.com/0/88/03b0d39583f48206768a7534e55bcpng.png',
    nickname: '审核',
    registerTime: '2025/11/25',
    status: '在线'
  }
])

const totalUsers = computed(() => users.value.length)

const filteredUsers = computed(() => {
  let filtered = users.value
  
  if (searchKeyword.value) {
    filtered = filtered.filter(user => 
      user.nickname.includes(searchKeyword.value) || 
      user.id.includes(searchKeyword.value)
    )
  }
  
  if (userFilter.value !== 'all') {
    filtered = filtered.filter(user => {
      if (userFilter.value === 'active') return user.status === '在线'
      if (userFilter.value === 'disabled') return user.status !== '在线'
      return true
    })
  }
  
  return filtered
})

const handlePageChange = (page) => {
  currentPage.value = page
}

const handleDeleteUser = async (user) => {
  try {
    await ElMessageBox.confirm(
      `确定要删除用户 ${user.nickname} 吗？`,
      '确认删除',
      {
        confirmButtonText: '确定',
        cancelButtonText: '取消',
        type: 'warning',
      }
    )
    
    // 这里应该调用删除API
    const index = users.value.findIndex(u => u.id === user.id)
    if (index > -1) {
      users.value.splice(index, 1)
    }
    
    ElMessage.success('删除成功')
  } catch {
    ElMessage.info('已取消删除')
  }
}
</script>

<style scoped>
.user-management {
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

.search-section {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 24px;
  padding: 20px;
  background: white;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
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