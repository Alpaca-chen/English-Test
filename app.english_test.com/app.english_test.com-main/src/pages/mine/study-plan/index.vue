<template>
  <view class="study-plan-page">
    <view class="header-section">
      <view class="header-top">
        <view class="back-btn" @tap="goBack">
          <text class="back-icon">‹</text>
        </view>
        <text class="header-title">学习计划</text>
      </view>
    </view>

    <view class="plan-card current-plan">
      <view class="plan-header">
        <text class="plan-title">当前计划</text>
        <view class="progress-circle">
          <text class="progress-text">50%</text>
        </view>
      </view>
      <view v-if="currentBookNameDisplay" class="plan-content">
        <view class="content-row">
          <view class="book-cover">
            <view class="level-badge">
              <text class="level-text">{{ currentBookNameDisplay.substring(0, 2) }}</text>
              <text class="level-desc">{{ currentBookNameDisplay.substring(2, 8) }}</text>
            </view>
            <text class="level-icon">📖</text>
          </view>
          <view class="stats-info">
            <view class="stat-item">
              <text class="stat-number">{{ currentBookWordCount }}</text>
              <text class="stat-label">词</text>
            </view>
            <view class="stat-item">
              <text class="stat-number">{{ currentDailyWords }}</text>
              <text class="stat-label">词/天</text>
            </view>
          </view>
        </view>
      </view>
      <view v-else class="empty-current-plan">
        <text class="empty-text">暂无当前计划</text>
      </view>
    </view>

    <view class="plan-card new-plan">
      <view class="plan-header">
        <text class="plan-title">新计划</text>
      </view>
      <view v-if="bookNameDisplay" class="plan-content">
        <view class="content-row" @tap="switchBook">
          <view class="book-cover">
            <view class="level-badge orange">
              <text class="level-text">{{ bookNameDisplay.substring(0, 2) }}</text>
              <text class="level-desc">{{ bookNameDisplay.substring(2, 8) }}</text>
            </view>
            <text class="level-icon">🎯</text>
          </view>
          <view class="stats-info">
            <view class="stat-item">
              <text class="stat-number">{{ bookWordCount }}</text>
              <text class="stat-label">词</text>
            </view>
            <view class="stat-item">
              <text class="stat-number">
                <view class="quantity-control">
                  <text class="minus" @tap.stop="decreaseDaily">−</text>
                  <text class="number">{{ dailyWords }}</text>
                  <text class="plus" @tap.stop="increaseDaily">+</text>
                </view>
              </text>
              <text class="stat-label">词/天</text>
            </view>
          </view>
        </view>
        <view class="plan-actions">
          <text class="switch-btn" @tap="switchToCurrent">切换</text>
          <view class="confirm-btn" @tap="confirmPlan">
            <text class="check-icon">✓</text>
          </view>
        </view>
      </view>
      <view v-else class="empty-new-plan">
        <text class="empty-text">点击下方按钮选择词书</text>
        <view class="select-btn" @tap="switchBook">
          <text>选择词书</text>
        </view>
      </view>
    </view>
  </view>
</template>

<script setup lang="ts">
import { ref, watch, nextTick, onMounted } from 'vue'
import { useUserStore } from '@/stores/user'
import { studyPlanApi } from '@/api/study-plan'

const userStore = useUserStore()
const isSaving = ref(false)

// 当前计划的词书信息 - 初始化为空
const currentBookNameDisplay = ref('')
const currentBookWordCount = ref(0)
const currentDailyWords = ref(0)
const currentBookId = ref('')
const currentPlanId = ref('')

// 新计划的词书信息 - 初始化为空
const bookNameDisplay = ref('')
const bookWordCount = ref(0)
const dailyWords = ref(0)
const bookId = ref('')

// 监听userStore中的currentBook变化
watch(() => userStore.currentBook, (newBook) => {
  if (newBook && newBook.book_id) {
    bookNameDisplay.value = newBook.book_name
    bookWordCount.value = newBook.word_count
    bookId.value = newBook.book_id
    // 如果 dailyWords 为 0，设置默认值为 1
    if (dailyWords.value === 0) {
      dailyWords.value = 1
    }
  }
}, { immediate: false })

const goBack = () => {
  uni.navigateBack()
}

const increaseDaily = () => {
  dailyWords.value++
}

const decreaseDaily = () => {
  if (dailyWords.value > 0) {
    dailyWords.value--
  }
}

// 获取用户的当前计划
const loadCurrentPlan = async () => {
  try {
    const userId = userStore.userInfo?.id || ''
    if (!userId) {
      console.log('未登录，跳过加载计划')
      // 清空当前计划
      currentPlanId.value = ''
      currentBookNameDisplay.value = ''
      currentBookWordCount.value = 0
      currentDailyWords.value = 0
      currentBookId.value = ''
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
      currentPlanId.value = activePlan.plan_id
      currentBookNameDisplay.value = activePlan.plan_name.replace('学习计划', '')
      currentBookWordCount.value = activePlan.word_count
      currentDailyWords.value = activePlan.daily_words
      currentBookId.value = activePlan.book_id
    } else {
      console.log('未找到活跃计划，清空当前计划')
      // 清空当前计划
      currentPlanId.value = ''
      currentBookNameDisplay.value = ''
      currentBookWordCount.value = 0
      currentDailyWords.value = 0
      currentBookId.value = ''
    }
  } catch (error) {
    console.error('加载计划失败:', error)
    // 加载失败时也清空当前计划
    currentPlanId.value = ''
    currentBookNameDisplay.value = ''
    currentBookWordCount.value = 0
    currentDailyWords.value = 0
    currentBookId.value = ''
  }
}

const switchBook = () => {
  uni.navigateTo({
    url: '/pages/mine/study-plan/book'
  })
}

const switchToCurrent = async () => {
  if (isSaving.value) return
  if (!bookNameDisplay.value) {
    uni.showToast({
      title: '请先选择词书',
      icon: 'error',
      duration: 1500
    })
    return
  }
  
  isSaving.value = true
  try {
    const userId = userStore.userInfo?.id || `user_${Date.now()}`
    // 使用更短的 plan_id 格式
    const timestamp = Date.now().toString(36)
    const random = Math.random().toString(36).substring(2, 8)
    const planId = `plan_${timestamp}_${random}`.substring(0, 22)
    
    // 先保存数据到临时变量
    const tempBookName = bookNameDisplay.value
    const tempBookWordCount = bookWordCount.value
    const tempDailyWords = dailyWords.value
    const tempBookId = bookId.value
    
    console.log('切换前 - 新计划数据:', {
      tempBookName,
      tempBookWordCount,
      tempDailyWords,
      tempBookId
    })
    
    // 如果存在旧的当前计划，先将其设置为非活跃
    if (currentPlanId.value) {
      try {
        await studyPlanApi.update(currentPlanId.value, {
          is_active: 0
        })
        console.log('已将旧计划设置为非活跃:', currentPlanId.value)
      } catch (error) {
        console.error('更新旧计划失败:', error)
      }
    }
    
    // 创建新的当前计划
    const response = await studyPlanApi.create({
      plan_id: planId,
      user_id: userId,
      plan_name: `${tempBookName}学习计划`,
      book_id: tempBookId,
      word_count: tempBookWordCount,
      daily_words: tempDailyWords,
      is_active: 1
    })
    
    console.log('API 响应:', response)
    
    // 直接更新当前计划显示（不使用 nextTick）
    currentPlanId.value = planId
    currentBookNameDisplay.value = tempBookName
    currentBookWordCount.value = tempBookWordCount
    currentDailyWords.value = tempDailyWords
    currentBookId.value = tempBookId
    
    console.log('切换后 - 当前计划数据:', {
      currentBookNameDisplay: currentBookNameDisplay.value,
      currentBookWordCount: currentBookWordCount.value,
      currentDailyWords: currentDailyWords.value,
      currentBookId: currentBookId.value
    })
    
    // 清空新计划
    bookNameDisplay.value = ''
    bookWordCount.value = 0
    dailyWords.value = 0
    bookId.value = ''
    
    uni.showToast({
      title: '已切换为当前计划',
      icon: 'success',
      duration: 1500
    })
  } catch (error) {
    console.error('切换失败:', error)
    const errorMsg = error instanceof Error ? error.message : '切换失败，请检查网络连接'
    uni.showToast({
      title: errorMsg,
      icon: 'error',
      duration: 2000
    })
  } finally {
    isSaving.value = false
  }
}

const confirmPlan = async () => {
  if (isSaving.value) return
  
  isSaving.value = true
  try {
    const userId = userStore.userInfo?.id || `user_${Date.now()}`
    
    // 使用更短的 plan_id 格式
    const timestamp = Date.now().toString(36)
    const random = Math.random().toString(36).substring(2, 8)
    const planId = `plan_${timestamp}_${random}`.substring(0, 22)
    
    currentPlanId.value = planId
    
    await studyPlanApi.create({
      plan_id: planId,
      user_id: userId,
      plan_name: `${currentBookNameDisplay.value}学习计划`,
      book_id: currentBookId.value,
      word_count: currentBookWordCount.value,
      daily_words: currentDailyWords.value,
      is_active: 1
    })
    
    uni.showToast({
      title: `已保存计划，每日学习${currentDailyWords.value}词`,
      icon: 'success',
      duration: 2000
    })
    
    setTimeout(() => {
      uni.navigateBack()
    }, 2000)
  } catch (error) {
    const errorMsg = error instanceof Error ? error.message : '保存失败，请检查网络连接'
    uni.showToast({
      title: errorMsg,
      icon: 'error',
      duration: 2000
    })
  } finally {
    isSaving.value = false
  }
}

// 页面加载时获取用户的计划
onMounted(() => {
  loadCurrentPlan()
})
</script>

<style lang="scss" scoped>
.study-plan-page {
  min-height: 100vh;
  background: linear-gradient(180deg, #5dccf5 0%, #ffffff 40%);
  padding-bottom: 120rpx;
}

.header-section {
  padding: 20rpx 30rpx;
  display: flex;
  align-items: center;
}

.header-top {
  display: flex;
  align-items: center;
  gap: 16rpx;
  width: 100%;
}

.back-btn {
  width: 80rpx;
  height: 80rpx;
  background: rgba(255, 255, 255, 0.35);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;

  &:active {
    opacity: 0.7;
  }

  .back-icon {
    font-size: 48rpx;
    color: #fff;
    font-weight: bold;
  }
}

.header-title {
  font-size: 40rpx;
  font-weight: bold;
  color: #ffffff;
  flex: 1;
}

.plan-card {
  background: #ffffff;
  border-radius: 28rpx;
  padding: 32rpx;
  margin: 24rpx 16rpx;
  box-shadow: 0 8rpx 24rpx rgba(0, 0, 0, 0.08);
}

.plan-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 16rpx 20rpx;
  margin: -32rpx -32rpx 24rpx -32rpx;
  border-radius: 12rpx 12rpx 0 0;

  .current-plan & {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  }

  .new-plan & {
    background: linear-gradient(135deg, #87ceeb 0%, #87ceeb 100%);
  }
}

.plan-title {
  font-size: 32rpx;
  font-weight: bold;
  color: #ffffff;
}

.plan-content {
  display: flex;
  flex-direction: column;
  gap: 20rpx;
}

.content-row {
  display: flex;
  align-items: center;
  gap: 28rpx;
}

.book-cover {
  display: flex;
  align-items: center;
  justify-content: center;
  position: relative;
  flex-shrink: 0;
}

.level-badge {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border-radius: 16rpx;
  padding: 20rpx 24rpx;
  display: flex;
  flex-direction: column;
  gap: 6rpx;
  color: #ffffff;
  width: 160rpx;
  height: 200rpx;
  justify-content: center;
  align-items: center;
  text-align: center;
  position: relative;

  &.orange {
    background: linear-gradient(135deg, #ff9a56 0%, #ff7e5f 100%);
  }

  .new-plan & {
    background: linear-gradient(135deg, #ff9a56 0%, #ff7e5f 100%);
  }
}

.level-text {
  font-size: 32rpx;
  font-weight: bold;
}

.level-desc {
  font-size: 22rpx;
  opacity: 0.9;
}

.level-icon {
  font-size: 80rpx;
  position: absolute;
  bottom: 16rpx;
  right: 16rpx;
}

.stats-info {
  display: flex;
  flex-direction: column;
  gap: 16rpx;
  flex: 1;
}

.stat-item {
  display: flex;
  align-items: center;
  gap: 16rpx;
}

.stat-number {
  font-size: 48rpx;
  font-weight: bold;
  color: #999999;
  min-width: 80rpx;

  .current-plan & {
    color: #5a7dd8;
  }
}

.stat-label {
  font-size: 32rpx;
  color: #999999;
  font-weight: 500;
}

.quantity-control {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 14rpx;
  background: #ffffff;
  border-radius: 10rpx;
  padding: 8rpx 14rpx;

  .minus,
  .plus {
    font-size: 30rpx;
    color: #999999;
    width: 36rpx;
    height: 36rpx;
    display: flex;
    align-items: center;
    justify-content: center;

    &:active {
      opacity: 0.7;
    }
  }

  .number {
    font-size: 30rpx;
    font-weight: bold;
    color: #333333;
    min-width: 44rpx;
    text-align: center;
  }
}

.plan-actions {
  display: flex;
  align-items: center;
  gap: 16rpx;
  margin-top: 16rpx;
}

.switch-btn {
  flex: 1;
  background: #f5f5f5;
  border-radius: 12rpx;
  padding: 14rpx;
  text-align: center;
  font-size: 24rpx;
  color: #999999;

  &:active {
    opacity: 0.7;
  }
}

.confirm-btn {
  width: 72rpx;
  height: 72rpx;
  background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 8rpx 24rpx rgba(67, 233, 123, 0.4);

  &:active {
    transform: scale(0.95);
  }
}

.check-icon {
  font-size: 40rpx;
  color: #ffffff;
  font-weight: bold;
}

.progress-circle {
  position: relative;
  width: 80rpx;
  height: 80rpx;
  display: flex;
  align-items: center;
  justify-content: center;
}

.progress-text {
  font-size: 24rpx;
  font-weight: bold;
  color: #ffffff;
}

.empty-new-plan {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 60rpx 30rpx;
  gap: 30rpx;
}

.empty-text {
  font-size: 28rpx;
  color: #999999;
}

.select-btn {
  background: linear-gradient(135deg, #ff9a56 0%, #ff7e5f 100%);
  border-radius: 12rpx;
  padding: 16rpx 40rpx;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 4rpx 12rpx rgba(255, 126, 95, 0.3);

  text {
    font-size: 28rpx;
    color: #ffffff;
    font-weight: 500;
  }

  &:active {
    opacity: 0.8;
  }
}

.empty-current-plan {
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 60rpx 30rpx;
}

.empty-current-plan .empty-text {
  font-size: 28rpx;
  color: #999999;
}
</style>
