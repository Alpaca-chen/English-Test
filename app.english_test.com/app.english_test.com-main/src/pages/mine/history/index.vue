<template>
  <view class="history-page">
    <!-- 顶部导航 -->
    <view class="header-section">
      <view class="back-btn" @tap="goBack">
        <text class="back-icon">‹</text>
      </view>
      <text class="header-title">学习历史</text>
    </view>

    <!-- 学习历史列表容器 -->
    <view class="list-wrapper">
      <scroll-view class="history-list" scroll-y="true" show-scrollbar="true">
        <view class="history-item" v-for="(item, index) in historyList" :key="index">
          <text class="history-text">{{ item.text }}</text>
          <text class="history-meaning">{{ item.meaning }}</text>
        </view>
      </scroll-view>
      <view class="scrollbar-spacer"></view>
    </view>
  </view>
</template>

<script setup lang="ts">
import { ref } from 'vue'

// 学习历史列表数据
const historyList = ref([
  { text: 'discourage', meaning: 'vt.使灰心' },
  { text: 'apple', meaning: 'n.苹果' },
  { text: 'love', meaning: 'v/n.爱' },
  { text: 'hope', meaning: 'n.希望' },
  { text: 'peace', meaning: 'n.和平' },
  { text: 'courage', meaning: 'n.勇气' },
  { text: 'hear', meaning: 'v.听' },
  { text: 'joy', meaning: 'n.快乐' }
])

// 返回上一页
const goBack = () => {
  uni.navigateBack()
}
</script>

<style lang="scss" scoped>
.history-page {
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

.history-list {
  flex: 0 0 calc(100% - 20rpx);
  display: flex;
  flex-direction: column;
  gap: 16rpx;
  overflow-y: scroll;
  padding-right: 0;
  margin-right: 0;
}

.scrollbar-spacer {
  width: 80rpx;
  flex-shrink: 0;
  background: transparent;
}

.history-item {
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

.history-text {
  font-size: 36rpx;
  color: #333333;
  font-weight: 500;
  flex: 0 0 auto;
  white-space: nowrap;
}

.history-meaning {
  font-size: 32rpx;
  color: #5a7dd8;
  font-weight: 500;
  text-align: right;
  flex: 1;
  margin-left: 16rpx;
}
</style>
