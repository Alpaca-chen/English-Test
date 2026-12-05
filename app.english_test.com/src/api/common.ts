import { request } from '@/utils/request'
import type { ApiResponse } from './types'

export const commonApi = {
  // 上传文件
  upload(filePath: string) {
    return request<ApiResponse<{ url: string }>>({
      url: '/api/common/upload',
      method: 'POST',
      data: {
        file: filePath
      }
    })
  },

  // 获取配置信息
  getConfig() {
    return request<ApiResponse<Record<string, any>>>({
      url: '/api/common/config',
      method: 'GET'
    })
  }
} 