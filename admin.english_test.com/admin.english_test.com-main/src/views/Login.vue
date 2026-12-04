<template>
  <div class="login-container">
    <!-- 装饰性背景元素 -->
    <div class="bg-decoration bg-decoration-1"></div>
    <div class="bg-decoration bg-decoration-2"></div>
    <div class="bg-decoration bg-decoration-3"></div>
    
    <div class="login-card">
      <div class="login-header">
        <el-icon class="header-icon"><Document /></el-icon>
        <h2>Hello word!</h2>
        <h3>后台管理平台</h3>
      </div>
      
      <el-form :model="loginForm" class="login-form">
        <el-form-item>
          <el-input
            v-model="loginForm.username"
            placeholder="请输入账号"
            size="large"
            class="login-input"
          />
        </el-form-item>
        
        <el-form-item>
          <el-input
            v-model="loginForm.password"
            type="password"
            placeholder="请输入密码"
            size="large"
            class="login-input"
          />
        </el-form-item>
        
        <el-form-item>
          <div class="captcha-row">
            <el-input
              v-model="loginForm.captcha"
              placeholder="请输入验证码"
              size="large"
              class="captcha-input"
            />
            <div class="captcha-code">验证码</div>
          </div>
        </el-form-item>
        
        <el-form-item>
          <el-button
            type="primary"
            size="large"
            class="login-button"
            @click="handleLogin"
          >
            登录
          </el-button>
        </el-form-item>
      </el-form>
    </div>
  </div>
</template>

<script setup>
import { reactive } from 'vue'
import { useRouter } from 'vue-router'
import { Document } from '@element-plus/icons-vue'

const router = useRouter()

const loginForm = reactive({
  username: '',
  password: '',
  captcha: ''
})

const handleLogin = () => {
  // 直接跳转到首页
  router.push('/dashboard')
}
</script>

<style scoped>
.login-container {
  height: 100vh;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  display: flex;
  align-items: center;
  justify-content: center;
  position: relative;
  overflow: hidden;
}

.bg-decoration {
  position: absolute;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.1);
}

.bg-decoration-1 {
  width: 300px;
  height: 300px;
  top: -150px;
  left: -150px;
}

.bg-decoration-2 {
  width: 200px;
  height: 200px;
  top: 20%;
  right: -100px;
}

.bg-decoration-3 {
  width: 400px;
  height: 400px;
  bottom: -200px;
  left: 10%;
}

.login-card {
  background: white;
  border-radius: 20px;
  padding: 40px;
  width: 400px;
  box-shadow: 0 20px 40px rgba(0, 0, 0, 0.1);
  border: 2px solid #4A90E2;
}

.login-header {
  text-align: center;
  margin-bottom: 30px;
  background: linear-gradient(135deg, #4A90E2, #357ABD);
  color: white;
  padding: 20px;
  border-radius: 15px;
  margin: -20px -20px 30px -20px;
}

.header-icon {
  font-size: 24px;
  margin-bottom: 8px;
}

.login-header h2 {
  font-size: 24px;
  margin-bottom: 5px;
}

.login-header h3 {
  font-size: 18px;
  font-weight: normal;
}

.login-form {
  margin-top: 20px;
}

.login-input {
  margin-bottom: 15px;
}

.login-input :deep(.el-input__wrapper) {
  border-radius: 25px;
  padding: 0 20px;
}

.captcha-row {
  display: flex;
  gap: 10px;
  align-items: center;
}

.captcha-input {
  flex: 1;
}

.captcha-input :deep(.el-input__wrapper) {
  border-radius: 25px;
  padding: 0 20px;
}

.captcha-code {
  width: 80px;
  height: 40px;
  background: #f0f0f0;
  border: 1px solid #ddd;
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 14px;
  color: #666;
}

.login-button {
  width: 100%;
  border-radius: 25px;
  height: 45px;
  font-size: 16px;
  background: linear-gradient(135deg, #4A90E2, #357ABD);
  border: none;
}

.login-button:hover {
  background: linear-gradient(135deg, #357ABD, #2968A3);
}
</style>