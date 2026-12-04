<template>
  <div class="layout-container">
    <el-container>
      <!-- 侧边栏 -->
      <el-aside width="200px" class="sidebar">
        <div class="logo">
          <el-icon class="logo-icon"><Document /></el-icon>
          <span class="logo-text">Hello word!</span>
        </div>
        
        <el-menu
          :default-active="activeMenu"
          class="sidebar-menu"
          @select="handleMenuSelect"
          :collapse="false"
        >
          <el-menu-item index="/dashboard">
            <el-icon><House /></el-icon>
            <span>首页</span>
          </el-menu-item>
          
          <el-menu-item index="/users">
            <el-icon><User /></el-icon>
            <span>用户管理</span>
          </el-menu-item>
          
          <el-menu-item index="/words">
            <el-icon><Document /></el-icon>
            <span>词书管理</span>
          </el-menu-item>
        </el-menu>
        
        <div class="logout-section">
          <el-button
            type="danger"
            class="logout-btn"
            @click="handleLogout"
          >
            <el-icon><SwitchButton /></el-icon>
            退出登录
          </el-button>
        </div>
      </el-aside>
      
      <!-- 主内容区 -->
      <el-main class="main-content">
        <router-view />
      </el-main>
    </el-container>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { Document, House, User, SwitchButton } from '@element-plus/icons-vue'

const router = useRouter()
const route = useRoute()

const activeMenu = computed(() => route.path)

const handleMenuSelect = (index) => {
  router.push(index)
}

const handleLogout = () => {
  router.push('/login')
}
</script>

<style scoped>
.layout-container {
  height: 100vh;
  overflow: hidden;
}

.el-container {
  height: 100vh;
}

.sidebar {
  background: linear-gradient(180deg, #4A90E2 0%, #357ABD 100%);
  color: white;
  display: flex;
  flex-direction: column;
  width: 200px !important;
  min-width: 200px;
  max-width: 200px;
  height: 100vh !important;
  flex-shrink: 0;
  position: relative;
}

.logo {
  padding: 20px;
  text-align: center;
  border-bottom: 1px solid rgba(255, 255, 255, 0.2);
  margin-bottom: 20px;
  flex-shrink: 0;
}

.logo-icon {
  font-size: 24px;
  margin-bottom: 8px;
}

.logo-text {
  display: block;
  font-size: 18px;
  font-weight: bold;
}

.sidebar-menu {
  flex: 1;
  border: none;
  background: transparent;
  width: 200px;
  overflow-y: auto;
  min-height: 0;
}

.sidebar-menu :deep(.el-menu-item) {
  color: rgba(255, 255, 255, 0.8);
  margin: 5px 15px;
  border-radius: 8px;
  width: calc(100% - 30px);
  box-sizing: border-box;
}

.sidebar-menu :deep(.el-menu-item:hover) {
  background: rgba(255, 255, 255, 0.1);
  color: white;
}

.sidebar-menu :deep(.el-menu-item.is-active) {
  background: rgba(255, 255, 255, 0.2);
  color: white;
}

.logout-section {
  padding: 20px;
  border-top: 1px solid rgba(255, 255, 255, 0.2);
  flex-shrink: 0;
  margin-top: auto;
}

.logout-btn {
  width: 100%;
  background: rgba(255, 255, 255, 0.1);
  border: 1px solid rgba(255, 255, 255, 0.3);
  color: white;
}

.logout-btn:hover {
  background: rgba(255, 255, 255, 0.2);
}

.main-content {
  background: #f5f5f5;
  padding: 0;
  flex: 1;
  overflow-y: auto;
  height: 100vh;
}
</style>