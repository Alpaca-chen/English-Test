<template>
  <view class="login-container">
    <!-- 蓝色渐变背景 + Logo 和标题 -->
    <view class="login-header">
      <view class="logo-section">
        <view class="logo-icon">
          <view class="icon-inner">
            <view class="doc-icon"></view>
          </view>
        </view>
        <text class="title">Hello word!</text>
      </view>
    </view>

    <!-- 登录表单卡片 -->
    <view class="login-card">
      <!-- 手机号输入 -->
      <view class="form-group">
        <view class="label-row">
          <text class="label">手机号码</text>
          <text v-if="phoneError" class="error-hint">{{ phoneError }}</text>
        </view>
        <view class="input-wrapper" :class="{ error: phoneError }">
          <input
            v-model="form.phone"
            type="number"
            placeholder="请输入手机号"
            class="input-field"
            maxlength="11"
            @input="handlePhoneInput"
            @blur="validatePhone"
          />
          <text v-if="form.phone.length > 0" class="input-count">{{ form.phone.length }}/11</text>
        </view>
      </view>

      <!-- 验证码输入 -->
      <view class="form-group">
        <view class="label-row">
          <text class="label">验证码</text>
          <text v-if="codeError" class="error-hint">{{ codeError }}</text>
        </view>
        <view class="code-input-wrapper" :class="{ error: codeError }">
          <input
            v-model="form.code"
            type="number"
            placeholder="请输入验证码"
            class="code-input-field"
            maxlength="6"
            @input="handleCodeInput"
            @blur="validateCode"
          />
          <view class="code-input-count" v-if="form.code.length > 0">{{ form.code.length }}/6</view>
          <view class="code-divider"></view>
          <button
            class="get-code-btn"
            :class="{ 
              disabled: !canGetCode || codeLoading,
              countdown: countdown > 0
            }"
            :disabled="!canGetCode || codeLoading || countdown > 0"
            @click="getVerificationCode"
          >
            <text v-if="countdown === 0" class="code-btn-text">获取验证码</text>
            <text v-else class="code-btn-text">{{ countdown }}秒</text>
          </button>
        </view>
      </view>

      <!-- 登录按钮 -->
      <button
        class="login-btn"
        :class="{ disabled: !canLogin || loginLoading }"
        :disabled="!canLogin || loginLoading"
        @click="handleLogin"
      >
        <text v-if="!loginLoading" class="btn-icon">☐</text>
        <text v-else class="btn-loading">⟳</text>
        <text class="btn-text">{{ loginLoading ? '登录中...' : '手机号登录' }}</text>
      </button>

      <!-- 其他登录方式 -->
      <view class="divider">
        <view class="divider-line"></view>
        <text class="divider-text">其他登录方式</text>
        <view class="divider-line"></view>
      </view>

      <!-- 微信登录 -->
      <view class="other-login">
        <button class="wechat-btn" @click="handleWechatLogin" :disabled="wechatLoading">
          <view class="wechat-icon" :class="{ loading: wechatLoading }"></view>
        </button>
      </view>

      <!-- 成功提示 -->
      <view v-if="success" class="success-message">
        <text class="success-icon">✓</text>
        <text class="success-text">登录成功，正在跳转...</text>
      </view>

      <!-- 错误提示 -->
      <view v-if="error && !success" class="error-message">
        <text class="error-icon">!</text>
        <text class="error-text">{{ error }}</text>
      </view>
    </view>
  </view>
</template>

<script setup lang="ts">
import { ref, computed, onUnmounted } from 'vue'
import { userApi } from '@/api/user'
import { useUserStore } from '@/stores/user'

// 表单数据
const form = ref({
  phone: '',
  code: ''
})

// 验证错误
const phoneError = ref('')
const codeError = ref('')

// 状态
const codeLoading = ref(false)
const loginLoading = ref(false)
const wechatLoading = ref(false)
const error = ref('')
const success = ref(false)
const countdown = ref(0)
let countdownTimer: any = null

// 计算属性
const canGetCode = computed(() => {
  return form.value.phone.length === 11 && countdown.value === 0 && !phoneError.value
})

const canLogin = computed(() => {
  return form.value.phone.length === 11 && form.value.code.length === 6 && !phoneError.value && !codeError.value
})

const codeButtonText = computed(() => {
  if (countdown.value > 0) {
    return `${countdown.value}秒后重试`
  }
  return '获取验证码'
})

// 验证手机号格式
const validatePhone = () => {
  if (form.value.phone.length === 0) {
    phoneError.value = ''
    return true
  }

  if (form.value.phone.length < 11) {
    phoneError.value = '请输入11位手机号'
    return false
  }

  // 验证手机号格式（简单验证）
  const phoneRegex = /^1[3-9]\d{9}$/
  if (!phoneRegex.test(form.value.phone)) {
    phoneError.value = '手机号格式不正确'
    return false
  }

  phoneError.value = ''
  return true
}

// 验证验证码格式
const validateCode = () => {
  if (form.value.code.length === 0) {
    codeError.value = ''
    return true
  }

  if (form.value.code.length < 6) {
    codeError.value = '请输入6位验证码'
    return false
  }

  codeError.value = ''
  return true
}

// 处理手机号输入
const handlePhoneInput = () => {
  // 过滤非数字字符
  form.value.phone = form.value.phone.replace(/\D/g, '').slice(0, 11)
  
  // 实时验证
  if (form.value.phone.length === 11) {
    validatePhone()
  } else {
    phoneError.value = ''
  }
}

// 处理验证码输入
const handleCodeInput = () => {
  // 过滤非数字字符
  form.value.code = form.value.code.replace(/\D/g, '').slice(0, 6)
  
  // 实时验证
  if (form.value.code.length === 6) {
    validateCode()
  } else {
    codeError.value = ''
  }
}

// 获取验证码
const getVerificationCode = async () => {
  if (!canGetCode.value) return

  // 验证手机号
  if (!validatePhone()) {
    return
  }

  error.value = ''
  codeLoading.value = true

  try {
    // 调用真实 API 获取验证码
    await userApi.sendVerificationCode(form.value.phone)
    
    // 显示成功提示
    uni.showToast({
      title: '验证码已发送',
      icon: 'success',
      duration: 2000
    })
    
    startCountdown()
  } catch (err: any) {
    error.value = err.message || '获取验证码失败，请重试'
    
    // 显示错误提示
    uni.showToast({
      title: error.value,
      icon: 'error',
      duration: 2000
    })
  } finally {
    codeLoading.value = false
  }
}

// 启动倒计时
const startCountdown = () => {
  countdown.value = 60
  
  // 清除之前的计时器
  if (countdownTimer) {
    clearInterval(countdownTimer)
  }
  
  countdownTimer = setInterval(() => {
    countdown.value--
    if (countdown.value <= 0) {
      clearInterval(countdownTimer)
      countdownTimer = null
    }
  }, 1000)
}

// 处理登录
const handleLogin = async () => {
  if (!canLogin.value) return

  // 验证表单
  if (!validatePhone() || !validateCode()) {
    return
  }

  error.value = ''
  success.value = false
  loginLoading.value = true

  try {
    // 调用真实 API 登录
    const response = await userApi.phoneLogin({
      phone: form.value.phone,
      code: form.value.code
    })

    // 保存 token 和用户信息到 store
    const userStore = useUserStore()
    userStore.setToken(response.token)
    userStore.setUserInfo({
      id: response.user.id,
      nickname: response.user.nickname,
      avatar: response.user.avatar || ''
    })

    // 显示成功提示
    success.value = true
    uni.showToast({
      title: '登录成功',
      icon: 'success',
      duration: 1500
    })

    // 延迟跳转到首页
    setTimeout(() => {
      uni.reLaunch({
        url: '/pages/home/index'
      })
    }, 1500)
  } catch (err: any) {
    success.value = false
    error.value = err.message || '登录失败，请检查手机号和验证码'
    
    // 显示错误提示
    uni.showToast({
      title: error.value,
      icon: 'error',
      duration: 2000
    })
  } finally {
    loginLoading.value = false
  }
}

// 处理微信登录
const handleWechatLogin = async () => {
  error.value = ''
  success.value = false
  wechatLoading.value = true

  try {
    // 调用微信登录
    uni.login({
      provider: 'weixin',
      success: async (loginRes: any) => {
        try {
          // 调用真实 API 微信登录
          const response = await userApi.wechatLogin({
            code: loginRes.code
          })

          // 保存 token 和用户信息到 store
          const userStore = useUserStore()
          userStore.setToken(response.token)
          userStore.setUserInfo({
            id: response.user.id,
            nickname: response.user.nickname,
            avatar: response.user.avatar || ''
          })

          // 显示成功提示
          success.value = true
          uni.showToast({
            title: '登录成功',
            icon: 'success',
            duration: 1500
          })

          // 延迟跳转到首页
          setTimeout(() => {
            uni.reLaunch({
              url: '/pages/home/index'
            })
          }, 1500)
        } catch (err: any) {
          success.value = false
          error.value = err.message || '微信登录失败，请重试'
          
          uni.showToast({
            title: error.value,
            icon: 'error',
            duration: 2000
          })
          
          wechatLoading.value = false
        }
      },
      fail: () => {
        success.value = false
        error.value = '微信登录失败，请重试'
        
        uni.showToast({
          title: error.value,
          icon: 'error',
          duration: 2000
        })
        
        wechatLoading.value = false
      }
    })
  } catch (err: any) {
    success.value = false
    error.value = err.message || '微信登录失败，请重试'
    
    uni.showToast({
      title: error.value,
      icon: 'error',
      duration: 2000
    })
    
    wechatLoading.value = false
  }
}

// 清理计时器
onUnmounted(() => {
  if (countdownTimer) {
    clearInterval(countdownTimer)
  }
})
</script>

<style scoped lang="scss">
.login-container {
  min-height: 100vh;
  background: linear-gradient(180deg, #5dccf5 0%, #ffffff 40%);
  display: flex;
  flex-direction: column;
  padding: 0;
  align-items: center;
  padding-bottom: 60rpx;
}

.login-header {
  flex: 0 0 auto;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 120rpx 0 80rpx 0;
  width: 100%;
}

.logo-section {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 32rpx;
}

.logo-icon {
  width: 160rpx;
  height: 160rpx;
  background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 16rpx 48rpx rgba(79, 172, 254, 0.4);
  position: relative;
}

.icon-inner {
  width: 100%;
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
}

.doc-icon {
  width: 90rpx;
  height: 90rpx;
  background: #fff;
  border-radius: 12rpx;
  position: relative;

  &::before {
    content: '';
    position: absolute;
    top: 20rpx;
    left: 50%;
    transform: translateX(-50%);
    width: 50rpx;
    height: 4rpx;
    background: #4facfe;
    border-radius: 2rpx;
  }

  &::after {
    content: '';
    position: absolute;
    top: 38rpx;
    left: 50%;
    transform: translateX(-50%);
    width: 50rpx;
    height: 4rpx;
    background: #4facfe;
    border-radius: 2rpx;
  }
}

.title {
  font-size: 64rpx;
  font-weight: 700;
  color: #000;
  letter-spacing: 1rpx;
}

.login-card {
  background: #fff;
  border-radius: 32rpx;
  padding: 40rpx 32rpx;
  width: 90%;
  max-width: 600rpx;
  display: flex;
  flex-direction: column;
  box-shadow: 0 8rpx 32rpx rgba(0, 0, 0, 0.12);
}

.form-group {
  margin-bottom: 32rpx;
}

.label-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12rpx;
}

.label {
  font-size: 30rpx;
  color: #4a90e2;
  font-weight: 600;
}

.error-hint {
  font-size: 24rpx;
  color: #e74c3c;
  font-weight: 500;
}



.input-wrapper {
  position: relative;
  display: flex;
  align-items: center;
  border: 2rpx solid #d0d0d0;
  border-radius: 14rpx;
  background: #fff;
  transition: border-color 0.3s;
  min-height: 65rpx;

  &.error {
    border-color: #e74c3c;
    background: #fff5f5;
  }

  &:focus-within {
    border-color: #4a90e2;
  }
}

.input-field {
  flex: 1;
  padding: 16rpx 24rpx;
  border: none;
  font-size: 30rpx;
  box-sizing: border-box;
  background: transparent;
  color: #333;
  height: 65rpx;
  line-height: 65rpx;

  &::placeholder {
    color: #aaa;
  }
}

.input-count {
  padding: 0 16rpx;
  font-size: 24rpx;
  color: #999;
  white-space: nowrap;
}

.code-input-wrapper {
  position: relative;
  display: flex;
  align-items: center;
  border: 2rpx solid #d0d0d0;
  border-radius: 14rpx;
  background: #fff;
  transition: border-color 0.3s;
  min-height: 65rpx;
  overflow: hidden;

  &.error {
    border-color: #e74c3c;
    background: #fff5f5;
  }

  &:focus-within {
    border-color: #4a90e2;
  }
}

.code-input-field {
  flex: 1;
  padding: 16rpx 24rpx;
  border: none;
  font-size: 30rpx;
  box-sizing: border-box;
  background: transparent;
  color: #333;
  height: 65rpx;
  line-height: 65rpx;

  &::placeholder {
    color: #aaa;
  }
}

.code-input-count {
  padding: 0 12rpx;
  font-size: 24rpx;
  color: #999;
  white-space: nowrap;
}

.code-divider {
  width: 1rpx;
  height: 32rpx;
  background: #e0e0e0;
  margin: 0 8rpx;
}

.get-code-btn {
  padding: 0 20rpx;
  height: 65rpx;
  background: transparent;
  border: none;
  color: #4a90e2;
  font-size: 26rpx;
  font-weight: 600;
  cursor: pointer;
  white-space: nowrap;
  transition: all 0.3s;
  display: flex;
  align-items: center;
  justify-content: center;

  &:not(.disabled):active {
    background: rgba(74, 144, 226, 0.1);
  }

  &.disabled {
    color: #bbb;
    cursor: not-allowed;
    opacity: 0.6;
  }

  &.countdown {
    color: #999;
    cursor: not-allowed;
  }
}

.code-btn-text {
  font-size: 26rpx;
}

.login-btn {
  width: 100%;
  padding: 22rpx 0;
  background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
  color: #fff;
  border: none;
  border-radius: 14rpx;
  font-size: 32rpx;
  font-weight: 600;
  margin-top: 32rpx;
  cursor: pointer;
  transition: all 0.3s;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 12rpx;
  position: relative;
  box-shadow: 0 8rpx 24rpx rgba(79, 172, 254, 0.4);

  &:not(.disabled):active {
    transform: scale(0.98);
    opacity: 0.9;
  }

  &.disabled {
    background: #ccc;
    cursor: not-allowed;
    opacity: 0.7;
    box-shadow: none;
  }
}

.btn-icon {
  font-size: 32rpx;
  line-height: 1;
}

.btn-loading {
  font-size: 32rpx;
  line-height: 1;
  animation: spin 1s linear infinite;
}

.btn-text {
  font-size: 32rpx;
}

.divider {
  display: flex;
  align-items: center;
  margin: 40rpx 0;
  gap: 16rpx;
}

.divider-line {
  flex: 1;
  height: 1rpx;
  background: #ddd;
}

.divider-text {
  font-size: 26rpx;
  color: #999;
  flex: 0 0 auto;
}

.other-login {
  display: flex;
  justify-content: center;
  gap: 40rpx;
  margin-bottom: 20rpx;
}

.wechat-btn {
  width: 90rpx;
  height: 90rpx;
  border-radius: 50%;
  background: #f0f0f0;
  border: none;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: all 0.3s;
  padding: 0;
  box-shadow: 0 4rpx 12rpx rgba(0, 0, 0, 0.1);

  &:not(:disabled):active {
    background: #e0e0e0;
    transform: scale(0.95);
  }

  &:disabled {
    opacity: 0.6;
    cursor: not-allowed;
  }
}

.wechat-icon {
  width: 50rpx;
  height: 50rpx;
  background: #09b83e;
  border-radius: 50%;
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: transform 0.3s;

  &.loading {
    animation: spin 1s linear infinite;
  }

  &::before {
    content: '';
    position: absolute;
    width: 20rpx;
    height: 20rpx;
    background: #fff;
    border-radius: 50%;
    top: 8rpx;
    left: 50%;
    transform: translateX(-50%);
  }

  &::after {
    content: '';
    position: absolute;
    width: 28rpx;
    height: 20rpx;
    background: #fff;
    border-radius: 0 0 50% 50%;
    bottom: 6rpx;
    left: 50%;
    transform: translateX(-50%);
  }
}

.error-message {
  display: flex;
  align-items: center;
  gap: 12rpx;
  color: #e74c3c;
  font-size: 26rpx;
  margin-top: 20rpx;
  padding: 18rpx 24rpx;
  background: #ffe0e0;
  border-radius: 10rpx;
  border-left: 4rpx solid #e74c3c;
  animation: slideIn 0.3s ease-out;
}

.error-icon {
  font-size: 28rpx;
  font-weight: bold;
  flex-shrink: 0;
}

.error-text {
  flex: 1;
}

.success-message {
  display: flex;
  align-items: center;
  gap: 12rpx;
  color: #27ae60;
  font-size: 26rpx;
  margin-top: 20rpx;
  padding: 18rpx 24rpx;
  background: #e8f8f5;
  border-radius: 10rpx;
  border-left: 4rpx solid #27ae60;
  animation: slideIn 0.3s ease-out;
}

.success-icon {
  font-size: 28rpx;
  font-weight: bold;
  flex-shrink: 0;
}

.success-text {
  flex: 1;
}

@keyframes spin {
  from {
    transform: rotate(0deg);
  }
  to {
    transform: rotate(360deg);
  }
}

@keyframes slideIn {
  from {
    opacity: 0;
    transform: translateY(-10rpx);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
</style>
