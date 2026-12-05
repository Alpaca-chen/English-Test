<template>
  <view class="word-book-page">
    <!-- 顶部导航栏 -->
    <view class="header">
      <view class="header-top">
        <text class="back-btn" @tap="goBack">‹</text>
        <text class="title">我的词书</text>
        <view class="header-right">
          <text class="icon">⋯</text>
          <text class="icon">◯</text>
        </view>
      </view>

      <!-- 搜索框 -->
      <view class="search-box">
        <text class="search-icon">🔍</text>
        <input 
          class="search-input" 
          placeholder="搜索词书"
          v-model="searchText"
          @input="handleSearch"
        />
      </view>
    </view>

    <!-- 加载状态 -->
    <view v-if="loading" class="loading-state">
      <text class="loading-text">加载中...</text>
    </view>

    <!-- 词书列表 -->
    <view v-else class="word-book-list">
      <view 
        v-for="book in filteredBooks" 
        :key="book.book_id"
        class="book-item"
      >
        <!-- 左侧图片封面 -->
        <image 
          v-if="book.cover_image"
          class="book-cover"
          :src="book.cover_image"
          mode="aspectFill"
        />
        <view v-else class="book-cover-placeholder">
          <text class="placeholder-text">📖</text>
        </view>

        <!-- 中间内容 -->
        <view class="book-content">
          <text class="book-name">{{ book.book_name }}</text>
          <text class="book-desc">{{ book.word_count }}词</text>
        </view>

        <!-- 右侧状态 -->
        <view class="book-status">
          <text class="open-btn" @tap="openBook(book)">打开 ›</text>
        </view>
      </view>
    </view>

    <!-- 空状态 -->
    <view v-if="!loading && filteredBooks.length === 0" class="empty-state">
      <text class="empty-icon">📚</text>
      <text class="empty-text">暂无词书</text>
    </view>
  </view>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { vocabularyBookApi, type VocabularyBook } from '@/api/vocabulary-book'

// 搜索文本
const searchText = ref('')

// 加载状态
const loading = ref(false)

// 词书列表
const books = ref<VocabularyBook[]>([])

// 过滤后的词书列表
const filteredBooks = computed(() => {
  if (!searchText.value) {
    return books.value
  }
  return books.value.filter(book => 
    book.book_name.toLowerCase().includes(searchText.value.toLowerCase())
  )
})

// 获取词书列表
const fetchBooks = async () => {
  loading.value = true
  try {
    const response = await vocabularyBookApi.getList({ skip: 0, limit: 100 })
    
    // 处理分页响应格式
    if (response && response.items) {
      books.value = response.items
    } else if (Array.isArray(response)) {
      books.value = response
    } else {
      books.value = []
    }
  } catch (error) {
    console.error('获取词书列表失败:', error)
    uni.showToast({
      title: '获取词书失败',
      icon: 'error',
      duration: 2000
    })
  } finally {
    loading.value = false
  }
}

// 搜索处理
const handleSearch = () => {
  // 搜索逻辑已在 computed 中实现
}

// 打开词书 - 查看词书中的单词
const openBook = (book: VocabularyBook) => {
  console.log('openBook called with:', book.book_id, book.book_name)
  uni.showToast({
    title: '正在打开...',
    icon: 'loading',
    duration: 1000
  })
  setTimeout(() => {
    uni.navigateTo({
      url: `/pages/mine/word-book/word?bookId=${book.book_id}&bookName=${encodeURIComponent(book.book_name)}`,
      success: () => {
        console.log('Navigation success')
      },
      fail: (error) => {
        console.error('Navigation failed:', error)
        uni.showToast({
          title: '页面跳转失败',
          icon: 'error',
          duration: 2000
        })
      }
    })
  }, 500)
}

// 返回上一页
const goBack = () => {
  uni.navigateBack()
}

// 页面加载时获取词书列表
onMounted(() => {
  fetchBooks()
})
</script>

<style lang="scss" scoped>
.word-book-page {
  min-height: 100vh;
  background: linear-gradient(180deg, #5dccf5 0%, #ffffff 40%);
  padding-bottom: 60rpx;
}

// 顶部导航栏
.header {
  background: linear-gradient(180deg, #5dccf5 0%, #4ab8e0 100%);
  padding: 0;
  position: sticky;
  top: 0;
  z-index: 100;
  box-shadow: 0 4rpx 12rpx rgba(0, 0, 0, 0.1);
}

.header-top {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 20rpx 24rpx;
  height: 88rpx;

  .back-btn {
    font-size: 48rpx;
    color: #fff;
    font-weight: bold;
    width: 60rpx;
    text-align: center;
  }

  .title {
    font-size: 32rpx;
    color: #fff;
    font-weight: bold;
    flex: 1;
    text-align: center;
  }

  .header-right {
    display: flex;
    gap: 20rpx;
    width: 60rpx;
    justify-content: flex-end;

    .icon {
      font-size: 32rpx;
      color: #fff;
    }
  }
}

// 搜索框
.search-box {
  display: flex;
  align-items: center;
  margin: 16rpx 24rpx 24rpx;
  background: #fff;
  border-radius: 24rpx;
  padding: 12rpx 20rpx;
  height: 72rpx;

  .search-icon {
    font-size: 28rpx;
    color: #999;
    margin-right: 12rpx;
  }

  .search-input {
    flex: 1;
    font-size: 28rpx;
    color: #333;
    background: transparent;
    border: none;
    outline: none;

    &::placeholder {
      color: #ccc;
    }
  }
}

// 加载状态
.loading-state {
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 120rpx 30rpx;

  .loading-text {
    font-size: 28rpx;
    color: #999;
  }
}

// 词书列表
.word-book-list {
  margin: 24rpx 24rpx;
  background: #fff;
  border-radius: 16rpx;
  overflow: hidden;
  box-shadow: 0 8rpx 24rpx rgba(0, 0, 0, 0.1);
}

.book-item {
  display: flex;
  align-items: center;
  padding: 24rpx;
  border-bottom: 2rpx solid #f0f0f0;
  gap: 20rpx;

  &:last-child {
    border-bottom: none;
  }

  &:active {
    background: #f8f8f8;
  }

  .book-cover {
    width: 100rpx;
    height: 133rpx;
    border-radius: 12rpx;
    flex-shrink: 0;
    object-fit: cover;
  }

  .book-cover-placeholder {
    width: 100rpx;
    height: 133rpx;
    border-radius: 12rpx;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;

    .placeholder-text {
      font-size: 48rpx;
    }
  }

  .book-content {
    flex: 1;
    display: flex;
    flex-direction: column;
    gap: 8rpx;

    .book-name {
      font-size: 28rpx;
      font-weight: bold;
      color: #333;
    }

    .book-desc {
      font-size: 24rpx;
      color: #999;
    }
  }

  .book-status {
    display: flex;
    align-items: center;
    gap: 12rpx;

    .current-badge {
      font-size: 24rpx;
      color: #999;
      padding: 8rpx 16rpx;
      background: #f0f0f0;
      border-radius: 20rpx;
    }

    .open-btn {
      font-size: 28rpx;
      color: #667eea;
      font-weight: bold;
    }
  }
}

// 空状态
.empty-state {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  padding: 120rpx 30rpx;
  gap: 20rpx;

  .empty-icon {
    font-size: 80rpx;
    opacity: 0.5;
  }

  .empty-text {
    font-size: 28rpx;
    color: #999;
  }
}
</style>
