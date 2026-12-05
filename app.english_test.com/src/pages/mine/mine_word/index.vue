<template>
  <view class="mine-word-page">
    <!-- 顶部导航 -->
    <view class="header-section">
      <view class="back-btn" @tap="goBack">
        <text class="back-icon">‹</text>
      </view>
      <text class="header-title">生词库</text>
    </view>

    <!-- 生词列表容器 -->
    <view class="list-wrapper">
      <scroll-view class="word-list" scroll-y="true" show-scrollbar="true">
        <view class="word-item" v-for="(word, index) in wordList" :key="index">
          <text class="word-text">{{ word.text }}</text>
          <text class="word-meaning">{{ word.meaning }}</text>
        </view>
      </scroll-view>
      <view class="scrollbar-spacer"></view>
    </view>

    <!-- 开始学习按钮 -->
    <view class="start-btn" @tap="startStudy">
      <text class="btn-text">开始学习</text>
    </view>
  </view>
</template>

<script setup lang="ts">
import { ref } from 'vue'

// 生词列表数据
const wordList = ref([
  { text: 'discourage', meaning: 'vt.使灰心' },
  { text: 'apple', meaning: 'n.苹果' },
  { text: 'love', meaning: 'v/n.爱' },
  { text: 'hope', meaning: 'n.希望' },
  { text: 'peace', meaning: 'n.和平' },
  { text: 'courage', meaning: 'n.勇气' },
  { text: 'hear', meaning: 'v.听' }
])

// 返回上一页
const goBack = () => {
  uni.navigateBack()
}

// 开始学习
const startStudy = () => {
  uni.navigateTo({
    url: '/pages/learn/word-bank-study/index'
  })
}
</script>

<style lang="scss" scoped>
.mine-word-page {
  min-height: 100vh;
  background: linear-gradient(180deg, #5dccf5 0%, #ffffff 40%);
  display: flex;
  flex-direction: column;
  padding: 20rpx 16rpx 40rpx;
}

.header-section {
  padding: 20rpx 30rpx;
  display: flex;
  align-items: center;
  gap: 16rpx;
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
  flex-shrink: 0;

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

.header-title {
  font-size: 40rpx;
  font-weight: bold;
  color: #ffffff;
  flex: 1;
}

.list-wrapper {
  flex: 1;
  background: #ffffff;
  border-radius: 24rpx;
  padding: 28rpx 24rpx 28rpx 24rpx;
  box-shadow: 0 12rpx 32rpx rgba(0, 0, 0, 0.15);
  display: flex;
  overflow: hidden;
  margin-bottom: 20rpx;
  min-height: 700rpx;
}

.word-list {
  flex: 0 0 calc(100% - 20rpx);
  display: flex;
  flex-direction: column;
  gap: 16rpx;
  overflow-y: scroll;
  padding-right: 0;
  margin-right: 0;
}

.scrollbar-spacer {
  width: 40rpx;
  flex-shrink: 0;
  background: transparent;
}

.word-item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 24rpx 24rpx;
  background: #f8f8f8;
  border-radius: 16rpx;
  border: 2rpx solid #e0e0e0;
  transition: all 0.2s;
  min-height: 80rpx;
  flex-shrink: 0;
  margin-bottom: 32rpx;

  &:active {
    background: #f0f0f0;
    transform: scale(0.98);
  }
}

.word-text {
  font-size: 40rpx;
  color: #333333;
  font-weight: 500;
  flex: 0 0 auto;
  white-space: nowrap;
}

.word-meaning {
  font-size: 36rpx;
  color: #5a7dd8;
  font-weight: 500;
  text-align: right;
  flex: 1;
  margin-left: 16rpx;
}

.start-btn {
  width: calc(100% - 32rpx);
  height: 100rpx;
  background: linear-gradient(135deg, #5dccf5 0%, #4db8e8 100%);
  border-radius: 44rpx;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 8rpx 24rpx rgba(93, 204, 245, 0.4);
  transition: all 0.2s;
  margin: 0 16rpx;

  &:active {
    transform: scale(0.98);
    box-shadow: 0 4rpx 16rpx rgba(93, 204, 245, 0.3);
  }

  .btn-text {
    font-size: 36rpx;
    font-weight: bold;
    color: #ffffff;
  }
}
</style>
