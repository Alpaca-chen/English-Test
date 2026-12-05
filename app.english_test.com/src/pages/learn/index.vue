<template>
  <view class="learn-page">
    <!-- 顶部区域 -->
    <view class="header-section">
    </view>

    <!-- 当前计划卡片 -->
    <view class="plan-card">
      <view class="plan-header">
        <text class="plan-title">当前计划</text>
        <text class="plan-icon">🕐</text>
      </view>
      <view class="plan-content">
        <view class="level-card">
          <text class="level-title">{{ currentPlanName.substring(0, 4) }}</text>
          <text class="level-status">{{ currentPlanStatus }}</text>
          <text class="level-icon">{{ planIcon }}</text>
        </view>
        <view class="today-card">
          <text class="today-label">{{ isLearningCompleted ? '今日学习' : '今日应学' }}</text>
          <text class="today-number">{{ isLearningCompleted ? '已完成' : todayWords }}</text>
          <text class="today-unit">{{ isLearningCompleted ? '' : '词' }}</text>
        </view>
      </view>
    </view>

    <!-- 学习功能列表 -->
    <view class="function-list">
      <view class="function-item" @click="startLearn">
        <view class="function-icon blue">
          <text class="icon-text">📄</text>
        </view>
        <view class="function-info">
          <text class="function-title">Hello world!</text>
          <text class="function-desc">开始学习新词</text>
        </view>
      </view>

      <view class="function-item" @click="openWordBank">
        <view class="function-icon cyan">
          <text class="icon-text">✏️</text>
        </view>
        <view class="function-info">
          <text class="function-title">Word Bank</text>
          <text class="function-desc">生词库针对学习</text>
        </view>
      </view>
    </view>
  </view>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { onShow } from '@dcloudio/uni-app'
import { useUserStore } from '@/stores/user'
import { studyPlanApi } from '@/api/study-plan'

const userStore = useUserStore()

// 当前计划数据
const currentPlanName = ref('暂无计划')
const currentPlanStatus = ref('未开始')
const todayWords = ref(0)
const planIcon = ref('📖')
const isLearningCompleted = ref(false)

// 获取用户的当前计划
const loadCurrentPlan = async () => {
  try {
    const userId = userStore.userInfo?.id || ''
    if (!userId) {
      console.log('未登录，跳过加载计划')
      return
    }
    
    // 获取用户的计划列表
    const response = await studyPlanApi.getList({ skip: 0, limit: 100 })
    
    console.log('获取计划列表:', response)
    
    let planList = []
    if (response && response.items) {
      planList = response.items
    } else if (Array.isArray(response)) {
      planList = response
    }
    
    // 找到 is_active = 1 的计划作为当前计划
    const activePlan = planList.find((plan: any) => plan.is_active === 1)
    
    if (activePlan) {
      console.log('找到活跃计划:', activePlan)
      // 提取词书名称（去掉"学习计划"后缀）
      const bookName = activePlan.plan_name.replace('学习计划', '')
      currentPlanName.value = bookName
      todayWords.value = activePlan.daily_words
      currentPlanStatus.value = '进行中'
      planIcon.value = '⚡'
      
      // 检查今日是否已完成学习
      checkTodayCompletion(userId, activePlan.book_id)
    } else {
      console.log('未找到活跃计划')
      currentPlanName.value = '暂无计划'
      currentPlanStatus.value = '未开始'
      todayWords.value = 0
      planIcon.value = '📖'
      isLearningCompleted.value = false
    }
  } catch (error) {
    console.error('加载计划失败:', error)
  }
}

// 检查今日是否已完成学习
const checkTodayCompletion = (userId: string, bookId: string) => {
  try {
    // 获取今天的日期
    const today = new Date()
    const dateStr = today.toISOString().split('T')[0]
    
    // 使用本地存储来标记
    const completionKey = `learning_completed_${userId}_${dateStr}`
    const isCompleted = localStorage.getItem(completionKey) === 'true'
    isLearningCompleted.value = isCompleted
    
    console.log('今日学习完成状态:', isCompleted, '完成key:', completionKey)
  } catch (error) {
    console.error('检查学习完成状态失败:', error)
  }
}

const startLearn = () => {
  uni.navigateTo({
    url: '/pages/learn/word-study/index'
  })
}

const openWordBank = () => {
  uni.navigateTo({
    url: '/pages/learn/word-bank-study/index'
  })
}

// 页面加载时获取计划
onMounted(() => {
  loadCurrentPlan()
})

// 页面显示时重新加载计划（从其他页面返回时触发）
onShow(() => {
  loadCurrentPlan()
})
</script>

<style lang="scss" scoped>
.learn-page {
  min-height: 100vh;
  background: linear-gradient(180deg, #a8d5f5 0%, #e8f4fc 100%);
  padding-bottom: 120rpx;
}

.header-section {
  position: relative;
  padding: 60rpx 30rpx;
  height: auto;
}

.plan-card {
  margin: 20rpx 20rpx 32rpx;
}

.plan-card {
  background: rgba(255, 255, 255, 0.9);
  border-radius: 24rpx;
  padding: 32rpx;
  margin-bottom: 32rpx;
  box-shadow: 0 8rpx 24rpx rgba(0, 0, 0, 0.08);
}

.plan-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 24rpx;
  padding: 16rpx 24rpx;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border-radius: 16rpx;
}

.plan-title {
  font-size: 36rpx;
  font-weight: bold;
  color: #ffffff;
}

.plan-icon {
  font-size: 40rpx;
}

.plan-content {
  display: flex;
  gap: 24rpx;
}

.level-card {
  flex: 1;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border-radius: 20rpx;
  padding: 32rpx 24rpx;
  position: relative;
  overflow: hidden;
  display: flex;
  flex-direction: column;
  align-items: flex-start;
}

.level-title {
  font-size: 40rpx;
  font-weight: bold;
  color: #ffffff;
  margin-bottom: 8rpx;
}

.level-status {
  font-size: 28rpx;
  color: rgba(255, 255, 255, 0.9);
}

.level-icon {
  position: absolute;
  right: 24rpx;
  bottom: 24rpx;
  font-size: 120rpx;
  opacity: 0.8;
}

.today-card {
  flex: 1;
  background: #ffffff;
  border-radius: 20rpx;
  padding: 32rpx 24rpx;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  box-shadow: 0 4rpx 12rpx rgba(0, 0, 0, 0.05);
}

.today-label {
  font-size: 28rpx;
  color: #666666;
  margin-bottom: 16rpx;
}

.today-number {
  font-size: 96rpx;
  font-weight: bold;
  color: #333333;
  line-height: 1;
}

.today-unit {
  font-size: 28rpx;
  color: #999999;
  margin-top: 8rpx;
}

.function-list {
  display: flex;
  flex-direction: column;
  gap: 24rpx;
  padding: 0 20rpx;
}

.function-item {
  background: #ffffff;
  border-radius: 24rpx;
  padding: 32rpx;
  display: flex;
  align-items: center;
  gap: 24rpx;
  box-shadow: 0 8rpx 24rpx rgba(0, 0, 0, 0.08);
  transition: transform 0.2s;
  
  &:active {
    transform: scale(0.98);
  }
}

.function-icon {
  width: 96rpx;
  height: 96rpx;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  
  &.blue {
    background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
  }
  
  &.cyan {
    background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%);
  }
}

.icon-text {
  font-size: 48rpx;
}

.function-info {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 8rpx;
}

.function-title {
  font-size: 36rpx;
  font-weight: bold;
  color: #333333;
}

.function-desc {
  font-size: 26rpx;
  color: #999999;
}
</style>
