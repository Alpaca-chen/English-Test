<template>
  <view class="word-page">
    <!-- 顶部导航 -->
    <view class="header-section">
      <view class="back-btn" @tap="goBack">
        <text class="back-icon">‹</text>
      </view>
      <text class="header-title">{{ bookName }}</text>
    </view>

    <!-- 单词列表 -->
    <view class="content-wrapper">
      <view v-if="words.length === 0" style="text-align: center; padding: 40rpx; color: #999;">
        <text>暂无单词数据</text>
      </view>
      <view class="word-item" v-for="(word, index) in words" :key="index">
        <text class="word-text">{{ word.word }}</text>
        <text class="word-meaning">{{ word.meaning }}</text>
      </view>
    </view>
  </view>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { vocabularyWordApi, type VocabularyWord } from '@/api/vocabulary-word'

interface Word {
  word: string
  meaning: string
}

// 词书名称
const bookName = ref('词书')

// 词书ID
const bookId = ref('')

// 单词列表
const words = ref<Word[]>([])

// 加载状态
const loading = ref(false)

// 本地词汇数据映射
const localWordsMap: { [key: string]: Word[] } = {
  'book_001': [
    { word: 'abandon', meaning: '放弃，抛弃' },
    { word: 'ability', meaning: '能力，才能' },
    { word: 'able', meaning: '能够，有能力的' },
    { word: 'about', meaning: '关于，大约' },
    { word: 'above', meaning: '在...上方' },
    { word: 'abroad', meaning: '在国外' },
    { word: 'absence', meaning: '缺席，不在' },
    { word: 'absolute', meaning: '绝对的，完全的' },
    { word: 'absorb', meaning: '吸收，吸引' },
    { word: 'abstract', meaning: '抽象的，摘要' }
  ],
  'book_002': [
    { word: 'academic', meaning: '学术的，学院的' },
    { word: 'accept', meaning: '接受，同意' },
    { word: 'access', meaning: '进入，访问' },
    { word: 'accident', meaning: '事故，意外' },
    { word: 'account', meaning: '账户，说明' },
    { word: 'achieve', meaning: '实现，完成' },
    { word: 'acid', meaning: '酸，尖刻的' },
    { word: 'acquire', meaning: '获得，学到' },
    { word: 'across', meaning: '穿过，在...对面' },
    { word: 'act', meaning: '行为，法案' }
  ],
  'book_003': [
    { word: 'action', meaning: '行动，作用' },
    { word: 'active', meaning: '活跃的，积极的' },
    { word: 'activity', meaning: '活动，活跃' },
    { word: 'actual', meaning: '实际的，真实的' },
    { word: 'adapt', meaning: '适应，改编' },
    { word: 'add', meaning: '加，增加' },
    { word: 'addition', meaning: '加法，增加' },
    { word: 'address', meaning: '地址，演讲' },
    { word: 'adequate', meaning: '充分的，足够的' },
    { word: 'adjust', meaning: '调整，适应' }
  ]
}

// 获取词汇数据
const fetchWords = async () => {
  if (!bookId.value) {
    console.log('No bookId provided, using default data')
    // 使用默认数据
    words.value = localWordsMap['book_001'] || []
    return
  }

  loading.value = true
  try {
    console.log('Fetching words for bookId:', bookId.value)
    const response = await vocabularyWordApi.getWordsByBook(bookId.value, { skip: 0, limit: 100 })
    
    console.log('API response:', response)
    
    // 处理响应数据
    let wordList: VocabularyWord[] = []
    
    if (response && response.data && Array.isArray(response.data)) {
      wordList = response.data
      console.log('Got words from response.data:', wordList.length)
    } else if (response && response.items && Array.isArray(response.items)) {
      wordList = response.items
      console.log('Got words from response.items:', wordList.length)
    } else if (Array.isArray(response)) {
      wordList = response
      console.log('Got words from array response:', wordList.length)
    } else {
      console.log('No words found in response, using local data')
      wordList = []
    }
    
    // 转换为显示格式
    if (wordList.length > 0) {
      words.value = wordList.map(item => ({
        word: item.english_word,
        meaning: item.chinese_meaning
      }))
      console.log('Words loaded successfully:', words.value.length)
    } else {
      // 如果API返回空数据，使用本地数据
      words.value = localWordsMap[bookId.value] || localWordsMap['book_001'] || []
      console.log('Using local data for bookId:', bookId.value, 'words count:', words.value.length)
    }
  } catch (error) {
    console.error('获取词汇列表失败:', error)
    // 如果API调用失败，使用本地数据
    words.value = localWordsMap[bookId.value] || localWordsMap['book_001'] || []
    console.log('API failed, using local data for bookId:', bookId.value, 'words count:', words.value.length)
  } finally {
    loading.value = false
  }
}

// 返回上一页
const goBack = () => {
  uni.navigateBack()
}

// 页面加载时获取数据
onMounted(() => {
  // 从路由参数获取词书ID和名称
  try {
    const pages = getCurrentPages()
    console.log('Pages length:', pages.length)
    
    if (pages && pages.length > 0) {
      const currentPage = pages[pages.length - 1] as any
      console.log('Current page:', currentPage)
      
      // 尝试多种方式获取查询参数
      let query = {}
      
      // 方式1: $route.query
      if (currentPage.$route?.query) {
        query = currentPage.$route.query
        console.log('Got query from $route.query:', query)
      }
      // 方式2: options.query
      else if (currentPage.options?.query) {
        query = currentPage.options.query
        console.log('Got query from options.query:', query)
      }
      // 方式3: options (直接)
      else if (currentPage.options) {
        query = currentPage.options
        console.log('Got query from options:', query)
      }
      // 方式4: $options
      else if ((currentPage as any).$options?.query) {
        query = (currentPage as any).$options.query
        console.log('Got query from $options.query:', query)
      }
      
      bookId.value = (query as any).bookId || ''
      bookName.value = (query as any).bookName ? decodeURIComponent((query as any).bookName) : '词书'
      
      console.log('Final bookId:', bookId.value)
      console.log('Final bookName:', bookName.value)
    }
  } catch (error) {
    console.error('获取路由参数失败:', error)
  }
  
  // 获取词汇数据
  fetchWords()
})
</script>

<style lang="scss" scoped>
.word-page {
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
  margin-bottom: 20rpx;
}

.back-btn {
  width: 80rpx;
  height: 80rpx;
  background: rgba(255, 255, 255, 0.35);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 4rpx 12rpx rgba(0, 0, 0, 0.08);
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

.content-wrapper {
  flex: 1;
  background: #ffffff;
  border-radius: 24rpx;
  padding: 24rpx;
  box-shadow: 0 12rpx 32rpx rgba(0, 0, 0, 0.15);
  margin-bottom: 20rpx;
  overflow-y: auto;
}

.word-item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 24rpx;
  background: #f8f8f8;
  border-radius: 16rpx;
  border: 2rpx solid #e0e0e0;
  margin-bottom: 16rpx;

  &:last-child {
    margin-bottom: 0;
  }

  &:active {
    background: #f0f0f0;
  }
}

.word-text {
  font-size: 36rpx;
  color: #333333;
  font-weight: 500;
  flex-shrink: 0;
}

.word-meaning {
  font-size: 32rpx;
  color: #5a7dd8;
  font-weight: 500;
  text-align: right;
  flex: 1;
  margin-left: 16rpx;
}
</style>
