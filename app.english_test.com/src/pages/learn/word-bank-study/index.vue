<template>
  <view class="word-bank-study-page">
    <!-- 顶部导航 -->
    <view class="header-section">
      <view class="back-btn" @tap="goBack">
        <text class="back-icon">‹</text>
      </view>
    </view>

    <!-- 顶部单词区域 -->
    <view class="word-header">
      <text class="word-title">{{ currentWord.word }}</text>
      <text class="word-type">{{ currentWord.type }}</text>
      <text class="word-meaning">{{ currentWord.meaning }}</text>
    </view>

    <!-- 发音区域 -->
    <view class="pronunciation-area">
      <view class="pronunciation-box" @click="playAudio">
        <text class="speaker-icon">🔊</text>
        <text class="pronunciation-text">{{ currentWord.pronunciation }}</text>
      </view>
    </view>

    <!-- 例句区域 -->
    <view class="example-section">
      <view class="example-card">
        <text class="example-en">{{ currentWord.example }}</text>
        <text class="example-zh">{{ currentWord.exampleZh }}</text>
      </view>

      <!-- 用法列表 -->
      <view class="usage-list">
        <view 
          v-for="(usage, index) in currentWord.usages" 
          :key="index"
          class="usage-item"
        >
          <text class="check-icon">✓</text>
          <view class="usage-content">
            <text class="usage-en">{{ usage.en }}</text>
            <text class="usage-zh">{{ usage.zh }}</text>
          </view>
        </view>
      </view>
    </view>

    <!-- 底部按钮 -->
    <view class="action-buttons">
      <view class="btn btn-primary" @click="mastered">
        已掌握
      </view>
      <view class="btn btn-secondary" @click="notMastered">
        未掌握
      </view>
    </view>
  </view>
</template>

<script setup lang="ts">
import { ref } from 'vue'

interface WordData {
  word: string
  type: string
  meaning: string
  pronunciation: string
  example: string
  exampleZh: string
  usages: Array<{
    en: string
    zh: string
  }>
}

// 生词库单词列表
const wordBankList = ref<WordData[]>([
  {
    word: 'discourage',
    type: 'vt.',
    meaning: '打消···的念头，阻止 使灰心',
    pronunciation: '[dɪsˈkʌrɪdʒ]',
    example: 'That may discourage people from smoking.',
    exampleZh: '这也许可以打消人们吸烟的念头。',
    usages: [
      { en: 'discourage smoking', zh: '制止吸烟' },
      { en: 'discourage sb from doing sth', zh: '打消某人做某事的念头' },
      { en: 'be discouraged by', zh: '因···而泄气' }
    ]
  },
  {
    word: 'persevere',
    type: 'vi.',
    meaning: '坚持，不懈',
    pronunciation: '[ˌpɜːrsəˈvɪr]',
    example: 'You must persevere in your studies.',
    exampleZh: '你必须坚持学习。',
    usages: [
      { en: 'persevere in', zh: '在···方面坚持' },
      { en: 'persevere with', zh: '继续进行' }
    ]
  },
  {
    word: 'ambitious',
    type: 'adj.',
    meaning: '有野心的，有抱负的',
    pronunciation: '[æmˈbɪʃəs]',
    example: 'He is ambitious to become a doctor.',
    exampleZh: '他有志成为医生。',
    usages: [
      { en: 'ambitious for', zh: '渴望得到' },
      { en: 'ambitious of', zh: '有···的野心' }
    ]
  },
  {
    word: 'resilient',
    type: 'adj.',
    meaning: '有弹性的，能恢复的',
    pronunciation: '[rɪˈzɪliənt]',
    example: 'The resilient material bounced back quickly.',
    exampleZh: '这种有弹性的材料迅速反弹。',
    usages: [
      { en: 'resilient to', zh: '对···有抵抗力' },
      { en: 'resilient from', zh: '从···中恢复' }
    ]
  },
  {
    word: 'meticulous',
    type: 'adj.',
    meaning: '一丝不苟的，细致的',
    pronunciation: '[məˈtɪkjələs]',
    example: 'She is meticulous about her work.',
    exampleZh: '她对工作一丝不苟。',
    usages: [
      { en: 'meticulous about', zh: '对···一丝不苟' },
      { en: 'meticulous in', zh: '在···方面细致' }
    ]
  }
])

// 当前单词索引
const currentIndex = ref(0)

// 当前单词
const currentWord = ref<WordData>(wordBankList.value[0])

// 返回上一页
const goBack = () => {
  uni.navigateBack()
}

// 播放发音
const playAudio = () => {
  uni.showToast({
    title: '播放发音',
    icon: 'none'
  })
}

// 已掌握
const mastered = () => {
  uni.showToast({
    title: '已标记为掌握',
    icon: 'success'
  })
  loadNextWord()
}

// 未掌握
const notMastered = () => {
  uni.showToast({
    title: '已加入复习列表',
    icon: 'none'
  })
  loadNextWord()
}

// 加载下一个单词
const loadNextWord = () => {
  setTimeout(() => {
    if (currentIndex.value < wordBankList.value.length - 1) {
      currentIndex.value++
      currentWord.value = wordBankList.value[currentIndex.value]
    } else {
      uni.showToast({
        title: '生词库学习完成',
        icon: 'success'
      })
      setTimeout(() => {
        uni.navigateBack()
      }, 1500)
    }
  }, 1000)
}
</script>

<style lang="scss" scoped>
.word-bank-study-page {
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
  padding: 80rpx 40rpx 40rpx;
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
  padding: 0 30rpx 20rpx;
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
  color: #333;
}

.example-section {
  flex: 1;
  padding: 0 30rpx;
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
  color: #333;
  line-height: 1.6;
  font-weight: 500;
}

.example-zh {
  font-size: 28rpx;
  color: #666;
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
  color: #333;
  font-weight: 500;
}

.usage-zh {
  font-size: 26rpx;
  color: #666;
}

.action-buttons {
  padding: 32rpx 30rpx;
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
</style>
