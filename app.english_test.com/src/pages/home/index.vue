<template>
  <view class="home-page">
    <!-- 顶部区域 -->
    <view class="header-section">
      <!-- Logo图标 -->
      <view class="logo-container">
        <view class="logo-circle">
          <view class="logo-icon">
            <text class="icon-book">📄</text>
          </view>
        </view>
      </view>

      <!-- 标题 -->
      <view class="title-container">
        <text class="main-title">Hello word!</text>
      </view>

      <!-- 搜索框 -->
      <view class="search-container">
        <view class="search-box">
          <input 
            type="text" 
            placeholder="请输入" 
            v-model="searchText"
            @confirm="handleSearch"
          />
          <view class="search-icon" @tap="handleSearch">
            <text>🔍</text>
          </view>
        </view>
      </view>
    </view>

    <!-- 每日一句卡片 -->
    <view class="daily-card">
      <view class="card-tag">#每日一句</view>
      <view class="card-content">
        <text class="sentence-en">Perfect understanding</text>
        <text class="sentence-en">will sometimes almost</text>
        <text class="sentence-en highlight">extinguish</text>
        <text class="sentence-en">pleasure.</text>
        <text class="sentence-cn">完全的理解有时几乎会使乐趣消失。</text>
      </view>
    </view>
  </view>
</template>

<script setup lang="ts">
import { ref } from 'vue'

// 搜索文本
const searchText = ref('')

// 搜索
const handleSearch = () => {
  if (searchText.value) {
    uni.showToast({ title: `搜索: ${searchText.value}`, icon: 'none' })
  }
}
</script>

<style lang="scss" scoped>
.home-page {
  min-height: 100vh;
  background: linear-gradient(180deg, #5dccf5 0%, #ffffff 40%);
  padding-bottom: 120rpx;
}

// 顶部区域
.header-section {
  position: relative;
  padding: 40rpx 30rpx 60rpx;
  display: flex;
  flex-direction: column;
  align-items: center;

  // Logo容器
  .logo-container {
    margin-top: 100rpx;
    margin-bottom: 50rpx;

    .logo-circle {
      width: 220rpx;
      height: 220rpx;
      background: linear-gradient(135deg, #4a9dd8 0%, #3d8bc7 100%);
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      box-shadow: 0 24rpx 60rpx rgba(74, 157, 216, 0.45);

      .logo-icon {
        width: 130rpx;
        height: 130rpx;
        background: #fff;
        border-radius: 24rpx;
        display: flex;
        align-items: center;
        justify-content: center;
        box-shadow: 0 4rpx 12rpx rgba(0, 0, 0, 0.1);

        .icon-book {
          font-size: 76rpx;
        }
      }
    }
  }

  // 标题
  .title-container {
    margin-bottom: 60rpx;

    .main-title {
      font-size: 72rpx;
      font-weight: bold;
      color: #333;
      text-align: center;
    }
  }

  // 搜索框
  .search-container {
    width: 100%;

    .search-box {
      position: relative;
      background: #fff;
      border-radius: 50rpx;
      padding: 24rpx 100rpx 24rpx 40rpx;
      box-shadow: 0 8rpx 24rpx rgba(0, 0, 0, 0.08);

      input {
        width: 100%;
        font-size: 28rpx;
        border: none;
        outline: none;
        color: #333;

        &::placeholder {
          color: #999;
        }
      }

      .search-icon {
        position: absolute;
        right: 20rpx;
        top: 50%;
        transform: translateY(-50%);
        width: 60rpx;
        height: 60rpx;
        background: #5ba3d8;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 32rpx;

        &:active {
          opacity: 0.8;
        }
      }
    }
  }
}

// 每日一句卡片
.daily-card {
  margin: 40rpx 30rpx 0;
  background: linear-gradient(180deg, #5a8db8 0%, #4a7ba7 50%, #3d6a92 100%);
  border-radius: 30rpx;
  padding: 40rpx;
  position: relative;
  overflow: hidden;
  box-shadow: 0 12rpx 40rpx rgba(0, 0, 0, 0.15);

  // 背景山景效果 - 多层叠加
  &::before {
    content: '';
    position: absolute;
    bottom: 0;
    left: 0;
    right: 0;
    height: 70%;
    background: linear-gradient(180deg, transparent 0%, rgba(45, 90, 123, 0.4) 50%, rgba(30, 60, 90, 0.7) 100%);
    z-index: 0;
  }

  &::after {
    content: '';
    position: absolute;
    bottom: 0;
    left: 0;
    right: 0;
    height: 50%;
    background: linear-gradient(180deg, transparent 0%, rgba(20, 50, 80, 0.5) 100%);
    z-index: 0;
  }

  .card-tag {
    position: relative;
    font-size: 28rpx;
    color: rgba(255, 255, 255, 0.9);
    margin-bottom: 30rpx;
    z-index: 1;
  }

  .card-content {
    position: relative;
    display: flex;
    flex-direction: column;
    z-index: 1;

    .sentence-en {
      font-size: 40rpx;
      color: #fff;
      line-height: 1.4;
      font-weight: 500;
      margin-bottom: 4rpx;

      &.highlight {
        color: #c8e86f;
      }
    }

    .sentence-cn {
      font-size: 28rpx;
      color: rgba(255, 255, 255, 0.9);
      margin-top: 30rpx;
      line-height: 1.5;
    }
  }
}
</style>