<template>
  <view class="discover-page">
    <!-- 顶部区域 -->
    <view class="header-section">
    </view>

    <!-- 进度条 -->
    <view class="progress-section">
      <view class="progress-bar">
        <view class="progress-fill" :style="{ width: progressPercentage + '%' }"></view>
      </view>
      <text class="progress-text">{{ currentQuestionIndex + 1 }} / {{ totalQuestions }}</text>
    </view>

    <!-- 顶部单词区域 -->
    <view class="word-header">
      <text class="word-title">{{ currentWord.en }}</text>
      <text class="word-phonetic">{{ currentWord.phonetic }}</text>
    </view>

    <!-- 定义列表区域 -->
    <view class="definitions-section">
      <view 
        class="definition-card" 
        v-for="(def, index) in currentWord.definitions" 
        :key="index"
        :class="getCardClass(index)"
        @tap="selectDefinition(index)"
      >
        <text class="def-text">{{ def }}</text>
      </view>
    </view>

    <!-- 结果提示 -->
    <view v-if="showResult" class="result-tip">
      <text v-if="isCorrect" class="result-text correct">✓ 正确！</text>
      <text v-else class="result-text incorrect">✗ 错误！正确答案是选项 {{ correctIndex + 1 }}</text>
    </view>
  </view>
</template>

<script setup lang="ts">
import { ref } from 'vue'

// 当前单词
const currentWord = ref({
  en: 'discourage',
  phonetic: '[dis\'kɑrɪdʒ]',
  definitions: [
    'vt. 打消...的念头，阻止　使灰心',
    'vi.努力，奋斗，斗争',
    'n.节约，节俭',
    'adj.起初的；原创的；原作的'
  ]
})

// 正确答案索引（第一个选项）
const correctIndex = ref(0)

// 选中的索引
const selectedIndex = ref(-1)

// 是否显示结果
const showResult = ref(false)

// 是否正确
const isCorrect = ref(false)

// 总题数（与学习计划中的单词数保持一致）
const totalQuestions = ref(20)

// 当前题目索引
const currentQuestionIndex = ref(0)

// 进度百分比
const progressPercentage = ref(0)

// 获取卡片的class
const getCardClass = (index: number) => {
  if (selectedIndex.value === -1) {
    return ''
  }
  
  if (index === correctIndex.value) {
    return 'correct-answer'
  }
  
  if (index === selectedIndex.value && index !== correctIndex.value) {
    return 'wrong-answer'
  }
  
  return ''
}

// 选择定义
const selectDefinition = (index: number) => {
  if (selectedIndex.value !== -1) {
    return // 已经选过了，不能再选
  }
  
  selectedIndex.value = index
  isCorrect.value = index === correctIndex.value
  showResult.value = true
  
  if (isCorrect.value) {
    uni.showToast({
      title: '正确！',
      icon: 'success'
    })
  } else {
    uni.showToast({
      title: '错误！',
      icon: 'none'
    })
  }
  
  // 延迟后加载下一题
  setTimeout(() => {
    loadNextQuestion()
  }, 1500)
}

// 加载下一题
const loadNextQuestion = () => {
  if (currentQuestionIndex.value < totalQuestions.value - 1) {
    currentQuestionIndex.value++
    progressPercentage.value = Math.round(((currentQuestionIndex.value + 1) / totalQuestions.value) * 100)
    
    // 重置状态
    selectedIndex.value = -1
    showResult.value = false
    isCorrect.value = false
  } else {
    // 所有题目完成
    uni.showToast({
      title: '考试完成！',
      icon: 'success'
    })
  }
}

const handleMenu = () => {
  uni.showToast({ title: '菜单', icon: 'none' })
}

const handleSettings = () => {
  uni.showToast({ title: '设置', icon: 'none' })
}
</script>

<style lang="scss" scoped>
.discover-page {
  min-height: 100vh;
  background: linear-gradient(180deg, #5dccf5 0%, #ffffff 40%);
  display: flex;
  flex-direction: column;
  padding-bottom: 120rpx;
}

.header-section {
  position: relative;
  padding: 60rpx 30rpx;
  height: auto;
}

.word-header {
  padding: 60rpx 40rpx 80rpx;
  text-align: center;
}

.word-title {
  display: block;
  font-size: 72rpx;
  font-weight: bold;
  color: #333333;
  margin-bottom: 16rpx;
}

.word-phonetic {
  display: block;
  font-size: 28rpx;
  color: #666666;
}

.definitions-section {
  flex: 1;
  padding: 40rpx 20rpx;
  display: flex;
  flex-direction: column;
  gap: 32rpx;
}

.definition-card {
  background: rgba(173, 216, 230, 0.3);
  border-radius: 24rpx;
  padding: 40rpx 30rpx;
  display: flex;
  flex-direction: column;
  gap: 16rpx;
  box-shadow: 0 4rpx 12rpx rgba(0, 0, 0, 0.05);
  border: 3rpx solid #5dccf5;//添加了选项的描边
}

.def-text {
  font-size: 32rpx;//选项字体大小
  color: #333333;
  line-height: 1.6;
}

.definition-card.correct-answer {
  background: rgba(76, 175, 80, 0.2);
  border-color: #4caf50;
}

.definition-card.wrong-answer {
  background: rgba(244, 67, 54, 0.2);
  border-color: #f44336;
}

.result-tip {
  padding: 32rpx 30rpx;
  text-align: center;
}

.result-text {
  font-size: 32rpx;
  font-weight: bold;
  
  &.correct {
    color: #4caf50;
  }
  
  &.incorrect {
    color: #f44336;
  }
}

.progress-section {
  padding: 20rpx 30rpx;
  display: flex;
  flex-direction: column;
  gap: 12rpx;
}

.progress-bar {
  width: 100%;
  height: 8rpx;
  background: rgba(255, 255, 255, 0.3);
  border-radius: 4rpx;
  overflow: hidden;
}

.progress-fill {
  height: 100%;
  background: linear-gradient(90deg, #4facfe 0%, #00f2fe 100%);
  border-radius: 4rpx;
  transition: width 0.3s ease;
}

.progress-text {
  font-size: 24rpx;
  color: #666666;
  text-align: center;
}
</style>