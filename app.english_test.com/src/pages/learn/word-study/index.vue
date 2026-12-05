<template>
  <view class="word-study-page">
    <!-- 顶部导航 -->
    <view class="header-section">
      <view class="back-btn" @tap="goBack">
        <text class="back-icon">‹</text>
      </view>
    </view>

    <!-- 进度条 -->
    <view class="progress-section">
      <view class="progress-bar">
        <view class="progress-fill" :style="{ width: progressPercentage + '%' }"></view>
      </view>
      <text class="progress-text">{{ currentWordIndex + 1 }} / {{ totalWords }}</text>
    </view>

    <!-- 顶部单词区域 -->
    <view class="word-header">
      <text class="word-title">{{ currentWord?.english_word || '加载中...' }}</text>
      <text class="word-meaning">{{ currentWord?.chinese_meaning }}</text>
    </view>

    <!-- 发音区域 -->
    <view class="pronunciation-area">
      <view class="pronunciation-box" @click="playAudio">
        <text class="speaker-icon">🔊</text>
        <text class="pronunciation-text">{{ currentWord?.phonetic_us || currentWord?.phonetic_uk || '暂无' }}</text>
      </view>
    </view>

    <!-- 例句区域 -->
    <view class="example-section">
      <view class="example-card">
        <text class="example-en">{{ currentWord?.example_sentence || '暂无例句' }}</text>
        <text class="example-zh">{{ currentWord?.example_translation || '' }}</text>
      </view>
    </view>

    <!-- 底部按钮 -->
    <view class="action-buttons">
      <view class="btn btn-primary" @click="knowWord">
        认识
      </view>
      <view class="btn btn-secondary" @click="unknownWord">
        不认识
      </view>
    </view>
  </view>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useUserStore } from '@/stores/user'
import { studyPlanApi } from '@/api/study-plan'
import { vocabularyWordApi } from '@/api/vocabulary-word'
import { studyRecordApi } from '@/api/study-record'
import { vocabularyBankApi } from '@/api/vocabulary-bank'

const userStore = useUserStore()

interface WordData {
  word_id: string
  english_word: string
  chinese_meaning: string
  phonetic_us?: string
  phonetic_uk?: string
  example_sentence?: string
  example_translation?: string
}

// 单词列表
const wordList = ref<WordData[]>([])

// 当前单词
const currentWord = ref<WordData | null>(null)

// 总单词数（与学习计划中的每日学习词数保持一致）
const totalWords = ref(0)

// 当前单词索引
const currentWordIndex = ref(0)

// 进度百分比
const progressPercentage = ref(0)

// 当前计划信息
const currentPlan = ref<any>(null)

// 学习记录
const studyRecords = ref<Array<{ word_id: string; result: number }>>([])

// 加载用户的当前计划和单词
const loadPlanAndWords = async () => {
  try {
    const userId = userStore.userInfo?.id || ''
    if (!userId) {
      uni.showToast({
        title: '未登录',
        icon: 'error'
      })
      return
    }
    
    // 获取用户的计划列表
    const planResponse = await studyPlanApi.getList({ skip: 0, limit: 100 })
    
    let planList = []
    if (planResponse && planResponse.items) {
      planList = planResponse.items
    } else if (Array.isArray(planResponse)) {
      planList = planResponse
    }
    
    // 找到活跃计划
    const activePlan = planList.find((plan: any) => plan.is_active === 1)
    
    if (!activePlan) {
      uni.showToast({
        title: '请先设置学习计划',
        icon: 'error'
      })
      setTimeout(() => {
        uni.navigateBack()
      }, 1500)
      return
    }
    
    currentPlan.value = activePlan
    totalWords.value = activePlan.daily_words
    
    console.log('当前计划:', activePlan)
    
    // 获取词书中的单词
    const wordsResponse = await vocabularyWordApi.getWordsByBook(activePlan.book_id, {
      skip: 0,
      limit: activePlan.daily_words
    })
    
    console.log('获取单词响应:', wordsResponse)
    
    let words = []
    if (wordsResponse && wordsResponse.data) {
      words = wordsResponse.data
    } else if (Array.isArray(wordsResponse)) {
      words = wordsResponse
    }
    
    wordList.value = words
    
    if (words.length > 0) {
      currentWord.value = words[0]
      progressPercentage.value = Math.round((1 / totalWords.value) * 100)
    }
    
    console.log('加载的单词:', words)
  } catch (error) {
    console.error('加载计划和单词失败:', error)
    uni.showToast({
      title: '加载失败，请重试',
      icon: 'error'
    })
  }
}

const playAudio = () => {
  uni.showToast({
    title: '播放发音',
    icon: 'none'
  })
}

const goBack = () => {
  uni.navigateBack()
}

const knowWord = () => {
  recordWord(1) // 1 表示认识
}

const unknownWord = () => {
  recordWord(0) // 0 表示不认识
}

// 将单词加入生词库
const addToVocabularyBank = async (word: WordData) => {
  try {
    const userId = userStore.userInfo?.id || ''
    if (!userId || !currentPlan.value) return
    
    // 生成 bank_id
    const timestamp = Date.now().toString(36)
    const random = Math.random().toString(36).substring(2, 8)
    const bankId = `bank_${timestamp}_${random}`.substring(0, 22)
    
    // 获取当前时间
    const now = new Date()
    const addTime = now.toISOString()
    
    console.log('添加单词到生词库:', {
      bankId,
      userId,
      wordId: word.word_id,
      bookId: currentPlan.value.book_id,
      addTime
    })
    
    await vocabularyBankApi.addWord({
      bank_id: bankId,
      user_id: userId,
      word_id: word.word_id,
      book_id: currentPlan.value.book_id,
      add_time: addTime,
      mastery_level: 0,
      error_count: 0
    })
    
    console.log('单词已添加到生词库')
  } catch (error) {
    console.error('添加到生词库失败:', error)
  }
}

// 记录单词学习结果
const recordWord = (result: number) => {
  if (!currentWord.value) return
  
  // 记录学习结果
  studyRecords.value.push({
    word_id: currentWord.value.word_id,
    result: result
  })
  
  // 如果用户选择"不认识"，添加到生词库
  if (result === 0) {
    addToVocabularyBank(currentWord.value)
  }
  
  uni.showToast({
    title: result === 1 ? '已标记为认识' : '已加入生词本',
    icon: 'success'
  })
  
  setTimeout(() => {
    loadNextWord()
  }, 1000)
}

// 加载下一个单词
const loadNextWord = () => {
  if (currentWordIndex.value < totalWords.value - 1) {
    currentWordIndex.value++
    progressPercentage.value = Math.round(((currentWordIndex.value + 1) / totalWords.value) * 100)
    
    if (currentWordIndex.value < wordList.value.length) {
      currentWord.value = wordList.value[currentWordIndex.value]
    }
  } else {
    // 所有单词学习完成，保存学习记录
    saveStudyRecord()
  }
}

// 保存学习记录到数据库
const saveStudyRecord = async () => {
  try {
    const userId = userStore.userInfo?.id || ''
    if (!userId || !currentPlan.value) return
    
    // 计算正确和错误的数量
    const correctCount = studyRecords.value.filter(r => r.result === 1).length
    const errorCount = studyRecords.value.filter(r => r.result === 0).length
    
    // 获取今天的日期
    const today = new Date()
    const dateStr = today.toISOString().split('T')[0]
    
    // 生成记录 ID
    const timestamp = Date.now().toString(36)
    const random = Math.random().toString(36).substring(2, 8)
    const recordId = `record_${timestamp}_${random}`.substring(0, 22)
    
    console.log('保存学习记录:', {
      recordId,
      userId,
      planId: currentPlan.value.plan_id,
      bookId: currentPlan.value.book_id,
      correctCount,
      errorCount,
      totalWords: totalWords.value,
      date: dateStr
    })
    
    // 保存学习记录
    await studyRecordApi.createRecord({
      record_id: recordId,
      user_id: userId,
      plan_id: currentPlan.value.plan_id,
      book_id: currentPlan.value.book_id,
      word_learn_count: totalWords.value,
      study_date: dateStr,
      study_type: 1,
      study_result: correctCount > errorCount ? 1 : 0,
      is_mastered: 0
    })
    
    console.log('学习记录已保存')
    
    // 生成统计 ID
    const statId = `stat_${timestamp}_${random}`.substring(0, 22)
    
    // 保存每日统计
    await studyRecordApi.createDailyStatistics({
      stat_id: statId,
      user_id: userId,
      stat_date: dateStr,
      new_learned_words: correctCount,
      tested_words: totalWords.value,
      correct_count: correctCount,
      error_count: errorCount,
      book_id: currentPlan.value.book_id
    })
    
    console.log('每日统计已保存')
    
    // 标记今日学习已完成
    const completionKey = `learning_completed_${userId}_${dateStr}`
    localStorage.setItem(completionKey, 'true')
    
    console.log('已标记今日学习完成')
    
    // 显示学习完成提示
    uni.showToast({
      title: '今日学习已完成！',
      icon: 'success',
      duration: 2500
    })
    
    setTimeout(() => {
      uni.navigateBack()
    }, 2500)
  } catch (error) {
    console.error('保存学习记录失败:', error)
    uni.showToast({
      title: '学习已完成，记录保存失败',
      icon: 'none',
      duration: 2000
    })
    setTimeout(() => {
      uni.navigateBack()
    }, 2500)
  }
}

// 页面加载时获取计划和单词
onMounted(() => {
  loadPlanAndWords()
})
</script>

<style lang="scss" scoped>
.word-study-page {
  min-height: 100vh;
  background: linear-gradient(180deg, #5dccf5 0%, #ffffff 40%);
  display: flex;
  flex-direction: column;
}

.header-section {
  padding: 20rpx 30rpx;
  display: flex;
  align-items: center;
}

.back-btn {
  width: 80rpx;
  height: 80rpx;
  background: rgba(255, 255, 255, 0.35);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  backdrop-filter: blur(20rpx);
  box-shadow: 0 4rpx 12rpx rgba(0, 0, 0, 0.08);

  &:active {
    opacity: 0.7;
    transform: scale(0.95);
  }

  .back-icon {
    font-size: 48rpx;
    color: #fff;
    font-weight: bold;
  }
}

.word-header {
  padding: 40rpx 40rpx 40rpx;
  text-align: center;
}

.word-title {
  display: block;
  font-size: 72rpx;
  font-weight: bold;
  color: #333333;
  margin-bottom: 16rpx;
}

.word-type {
  display: inline-block;
  font-size: 28rpx;
  color: #666666;
  margin-right: 16rpx;
}

.word-meaning {
  display: inline-block;
  font-size: 28rpx;
  color: #666666;
}

.pronunciation-area {
  padding: 0 40rpx 40rpx;
  display: flex;
  justify-content: center;
}

.pronunciation-box {
  background: rgba(255, 255, 255, 0.9);
  border-radius: 48rpx;
  padding: 20rpx 40rpx;
  display: flex;
  align-items: center;
  gap: 16rpx;
  box-shadow: 0 4rpx 12rpx rgba(0, 0, 0, 0.1);
}

.speaker-icon {
  font-size: 32rpx;
}

.pronunciation-text {
  font-size: 28rpx;
  color: #333333;
}

.example-section {
  flex: 1;
  padding: 0 40rpx;
  display: flex;
  flex-direction: column;
  gap: 24rpx;
}

.example-card {
  background: rgba(173, 216, 230, 0.3);
  border-radius: 24rpx;
  padding: 32rpx;
  display: flex;
  flex-direction: column;
  gap: 16rpx;
}

.example-en {
  font-size: 32rpx;
  color: #333333;
  line-height: 1.6;
  font-weight: 500;
}

.example-zh {
  font-size: 28rpx;
  color: #666666;
  line-height: 1.6;
}

.usage-list {
  background: rgba(173, 216, 230, 0.3);
  border-radius: 24rpx;
  padding: 24rpx;
  display: flex;
  flex-direction: column;
  gap: 24rpx;
}

.usage-item {
  display: flex;
  align-items: flex-start;
  gap: 16rpx;
}

.check-icon {
  width: 40rpx;
  height: 40rpx;
  background: rgba(0, 0, 0, 0.6);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #ffffff;
  font-size: 24rpx;
  flex-shrink: 0;
  margin-top: 4rpx;
}

.usage-content {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 8rpx;
}

.usage-en {
  font-size: 30rpx;
  color: #333333;
  font-weight: 500;
}

.usage-zh {
  font-size: 26rpx;
  color: #666666;
}

.action-buttons {
  padding: 32rpx 40rpx;
  padding-bottom: calc(32rpx + env(safe-area-inset-bottom));
  display: flex;
  gap: 24rpx;
}

.btn {
  flex: 1;
  height: 96rpx;
  border-radius: 48rpx;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 32rpx;
  font-weight: bold;
  transition: transform 0.2s;
  
  &:active {
    transform: scale(0.95);
  }
}

.btn-primary {
  background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
  color: #ffffff;
  box-shadow: 0 8rpx 24rpx rgba(79, 172, 254, 0.4);
}

.btn-secondary {
  background: #d0d0d0;
  color: #666666;
}

.progress-section {
  padding: 40rpx 30rpx 20rpx;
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
