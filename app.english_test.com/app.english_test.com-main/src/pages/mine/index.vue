<template>
  <view class="mine-page">
    <!-- 顶部区域 -->
    <view class="header-section">
    </view>

    <!-- 用户信息卡片 -->
    <view class="user-card">
      <view class="user-info">
        <image 
          class="avatar" 
          :src="userInfo.avatar" 
          mode="aspectFill"
        />
        <view class="info">
          <text class="nickname">{{ userInfo.nickname }}</text>
          <text class="user-id">{{ userInfo.id }}</text>
        </view>
      </view>
    </view>

    <!-- 统计卡片 -->
    <view class="stats-card">
      <view class="stat-item">
        <text class="stat-label">背单词</text>
        <text class="stat-value">{{ stats.backingWords }}</text>
        <text class="stat-unit">天</text>
      </view>
      <view class="stat-divider"></view>
      <view class="stat-item">
        <text class="stat-label">已背</text>
        <text class="stat-value">{{ stats.learned }}</text>
        <text class="stat-unit">词</text>
      </view>
    </view>

    <!-- 功能菜单 -->
    <view class="menu-section">
      <view 
        class="menu-item" 
        v-for="item in menuList" 
        :key="item.id"
        @tap="handleMenuClick(item)"
      >
        <view class="menu-left">
          <text class="menu-icon">{{ item.icon }}</text>
          <text class="menu-title">{{ item.title }}</text>
        </view>
        <text class="arrow">›</text>
      </view>
    </view>
  </view>
</template>

<script setup lang="ts">
import { ref, reactive } from 'vue'

// 用户信息
const userInfo = reactive({
  nickname: '想放假的汪星人',
  id: 'ID 123456',
  avatar: 'data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMTAwIiBoZWlnaHQ9IjEwMCIgdmlld0JveD0iMCAwIDEwMCAxMDAiIHhtbG5zPSJodHRwOi8vd3d3LnczLm9yZy8yMDAwL3N2ZyI+PGRlZnM+PGxpbmVhckdyYWRpZW50IGlkPSJhdmF0YXIiIHgxPSIwJSIgeTE9IjAlIiB4Mj0iMTAwJSIgeTI9IjEwMCUiPjxzdG9wIG9mZnNldD0iMCUiIHN0eWxlPSJzdG9wLWNvbG9yOiNmZjk4MDA7c3RvcC1vcGFjaXR5OjEiIC8+PHN0b3Agb2Zmc2V0PSIxMDAlIiBzdHlsZT0ic3RvcC1jb2xvcjojZmZiODMzO3N0b3Atb3BhY2l0eToxIiAvPjwvbGluZWFyR3JhZGllbnQ+PC9kZWZzPjxyZWN0IHdpZHRoPSIxMDAiIGhlaWdodD0iMTAwIiBmaWxsPSJ1cmwoI2F2YXRhcikiLz48dGV4dCB4PSI1MCUiIHk9IjUwJSIgZm9udC1zaXplPSI0MCIgZmlsbD0iI2ZmZiIgdGV4dC1hbmNob3I9Im1pZGRsZSIgZHk9Ii4zZW0iPvCfkao8L3RleHQ+PC9zdmc+'
})

// 统计数据
const stats = reactive({
  backingWords: 21,
  learned: 450
})

// 菜单列表
const menuList = ref([
  { id: 1, icon: '📋', title: '学习计划' },
  { id: 2, icon: '⏱', title: '学习历史' },
  { id: 3, icon: '💾', title: '生词库' },
  { id: 4, icon: '📖', title: '我的词书' },
  { id: 5, icon: '⚙', title: '设置' }
])

// 菜单项点击
const handleMenuClick = (item: any) => {
  if (item.id === 1) {
    // 学习计划
    uni.navigateTo({
      url: '/pages/mine/study-plan/index'
    })
  } else if (item.id === 2) {
    // 学习历史
    uni.navigateTo({
      url: '/pages/mine/history/index'
    })
  } else if (item.id === 3) {
    // 生词库
    uni.navigateTo({
      url: '/pages/mine/mine_word/index'
    })
  } else if (item.id === 4) {
    // 我的词书
    uni.navigateTo({
      url: '/pages/mine/word-book/index'
    })
  } else {
    uni.showToast({
      title: item.title,
      icon: 'none'
    })
  }
}
</script>

<style lang="scss" scoped>
.mine-page {
  min-height: 100vh;
  background: linear-gradient(180deg, #5dccf5 0%, #ffffff 40%);
  padding-bottom: 120rpx;
}

// 顶部区域
.header-section {
  position: relative;
  padding: 60rpx 30rpx;
  height: auto;
}

// 用户信息卡片
.user-card {
  position: relative;
  z-index: 2;
  margin: 20rpx 30rpx 20rpx;
  background: rgba(200, 235, 255, 0.6);
  border-radius: 20rpx;
  padding: 30rpx;
  box-shadow: 0 8rpx 24rpx rgba(0, 0, 0, 0.08);

  .user-info {
    display: flex;
    align-items: center;

    .avatar {
      width: 100rpx;
      height: 100rpx;
      border-radius: 50%;
      margin-right: 24rpx;
      flex-shrink: 0;
    }

    .info {
      flex: 1;
      display: flex;
      flex-direction: column;

      .nickname {
        font-size: 32rpx;
        font-weight: bold;
        color: #333;
        margin-bottom: 8rpx;
      }

      .user-id {
        font-size: 26rpx;
        color: #666;
      }
    }
  }
}

// 统计卡片
.stats-card {
  position: relative;
  z-index: 2;
  margin: 40rpx 30rpx;
  background: #1a1a1a;
  border-radius: 16rpx;
  padding: 24rpx 0;
  display: flex;
  overflow: hidden;

  .stat-item {
    flex: 1;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 8rpx;

    .stat-label {
      font-size: 26rpx;
      color: #fff;
    }

    .stat-value {
      font-size: 36rpx;
      font-weight: bold;
      color: #4a90e2;
    }

    .stat-unit {
      font-size: 26rpx;
      color: #fff;
    }
  }

  .stat-divider {
    width: 1rpx;
    height: 50rpx;
    background: rgba(255, 255, 255, 0.2);
    align-self: center;
  }
}

// 功能菜单
.menu-section {
  position: relative;
  z-index: 2;
  margin: 30rpx 30rpx;
  background: #fff;
  border-radius: 16rpx;
  overflow: hidden;
  box-shadow: 0 8rpx 24rpx rgba(0, 0, 0, 0.15);

  .menu-item {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 36rpx 30rpx;
    border-bottom: 3rpx solid #e0e0e0;

    &:last-child {
      border-bottom: none;
    }

    &:active {
      background: #f8f8f8;
    }

    .menu-left {
      display: flex;
      align-items: center;

      .menu-icon {
        font-size: 36rpx;
        margin-right: 20rpx;
      }

      .menu-title {
        font-size: 28rpx;
        color: #333;
      }
    }

    .arrow {
      font-size: 32rpx;
      color: #ccc;
    }
  }
}
</style>