<template>
  <div class="dashboard">
    <!-- 页面头部 -->
    <div class="page-header">
      <h1>首页</h1>
      <div class="header-actions">
        <el-button :icon="Refresh">数据刷新</el-button>
        <el-button :icon="Download">数据导出</el-button>
      </div>
    </div>
    
    <!-- 统计卡片 -->
    <div class="stats-cards">
      <div class="stat-card">
        <div class="stat-content">
          <div class="stat-info">
            <h3>总用户人数</h3>
            <div class="stat-number">52</div>
          </div>
          <div class="stat-icon">
            <el-icon><PieChart /></el-icon>
          </div>
        </div>
      </div>
      
      <div class="stat-card">
        <div class="stat-content">
          <div class="stat-info">
            <h3>总词库数量</h3>
            <div class="stat-number">16</div>
          </div>
          <div class="stat-icon">
            <el-icon><Document /></el-icon>
          </div>
        </div>
      </div>
      
      <div class="stat-card">
        <div class="stat-content">
          <div class="stat-info">
            <h3>在线人数</h3>
            <div class="stat-number">23</div>
          </div>
          <div class="stat-icon">
            <el-icon><User /></el-icon>
          </div>
        </div>
      </div>
    </div>
    
    <!-- 时间筛选 -->
    <div class="time-filter">
      <el-button 
        v-for="period in timePeriods" 
        :key="period.value"
        :type="selectedPeriod === period.value ? 'primary' : ''"
        @click="selectedPeriod = period.value"
      >
        {{ period.label }}
      </el-button>
    </div>
    
    <!-- 图表区域 -->
    <div class="charts-section">
      <div class="chart-container">
        <h3>用户活跃度</h3>
        <div class="chart" ref="userActivityChart"></div>
      </div>
      
      <div class="chart-container">
        <h3>词库使用热度排名</h3>
        <div class="chart" ref="wordUsageChart"></div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, nextTick } from 'vue'
import { Refresh, Download, PieChart, Document, User } from '@element-plus/icons-vue'
import * as echarts from 'echarts'

const selectedPeriod = ref('week')
const userActivityChart = ref(null)
const wordUsageChart = ref(null)

const timePeriods = [
  { label: '近7天', value: 'week' },
  { label: '近30天', value: 'month' },
  { label: '近一季度', value: 'quarter' },
  { label: '近一年', value: 'year' }
]

const initUserActivityChart = () => {
  const chart = echarts.init(userActivityChart.value)
  const option = {
    tooltip: {
      trigger: 'axis'
    },
    xAxis: {
      type: 'category',
      data: ['1月', '2月', '3月', '4月', '5月']
    },
    yAxis: {
      type: 'value'
    },
    series: [
      {
        name: '新注册用户数量',
        type: 'line',
        data: [120, 132, 101, 134, 90],
        smooth: true,
        lineStyle: {
          color: '#4A90E2'
        },
        itemStyle: {
          color: '#4A90E2'
        }
      },
      {
        name: '累计活跃用户数量',
        type: 'line',
        data: [220, 182, 191, 234, 290],
        smooth: true,
        lineStyle: {
          color: '#67C23A'
        },
        itemStyle: {
          color: '#67C23A'
        }
      }
    ],
    legend: {
      data: ['新注册用户数量', '累计活跃用户数量']
    }
  }
  chart.setOption(option)
}

const initWordUsageChart = () => {
  const chart = echarts.init(wordUsageChart.value)
  const option = {
    tooltip: {
      trigger: 'axis',
      axisPointer: {
        type: 'shadow'
      }
    },
    xAxis: {
      type: 'category',
      data: ['1月', '2月', '3月', '4月', '5月']
    },
    yAxis: {
      type: 'value'
    },
    series: [
      {
        name: '使用次数',
        type: 'bar',
        data: [100, 150, 200, 120, 180],
        itemStyle: {
          color: '#4A90E2'
        }
      }
    ]
  }
  chart.setOption(option)
}

onMounted(async () => {
  await nextTick()
  initUserActivityChart()
  initWordUsageChart()
})
</script>

<style scoped>
.dashboard {
  padding: 24px;
}

.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 24px;
}

.page-header h1 {
  font-size: 24px;
  color: #333;
  margin: 0;
}

.header-actions {
  display: flex;
  gap: 12px;
}

.stats-cards {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 24px;
  margin-bottom: 24px;
}

.stat-card {
  background: linear-gradient(135deg, #4A90E2, #357ABD);
  border-radius: 12px;
  padding: 24px;
  color: white;
  box-shadow: 0 4px 12px rgba(74, 144, 226, 0.3);
}

.stat-content {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.stat-info h3 {
  font-size: 16px;
  margin: 0 0 12px 0;
  opacity: 0.9;
}

.stat-number {
  font-size: 36px;
  font-weight: bold;
}

.stat-icon {
  font-size: 48px;
  opacity: 0.7;
}

.time-filter {
  margin-bottom: 24px;
  display: flex;
  gap: 12px;
}

.charts-section {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 24px;
}

.chart-container {
  background: white;
  border-radius: 12px;
  padding: 24px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}

.chart-container h3 {
  margin: 0 0 16px 0;
  font-size: 18px;
  color: #333;
}

.chart {
  height: 300px;
}
</style>