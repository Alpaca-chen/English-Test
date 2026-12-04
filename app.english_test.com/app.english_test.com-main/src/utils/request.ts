import { useUserStore } from '@/stores/user'

interface RequestOptions {
  url: string
  method?: 'GET' | 'POST' | 'PUT' | 'DELETE'
  data?: any
  header?: any
  timeout?: number
}

// 构建查询字符串
function buildQueryString(params: any): string {
  if (!params || typeof params !== 'object') return ''

  const queryParts = Object.entries(params)
    .filter(([, value]) => value !== null && value !== undefined)
    .map(([key, value]) => `${encodeURIComponent(key)}=${encodeURIComponent(String(value))}`)

  return queryParts.length > 0 ? '?' + queryParts.join('&') : ''
}

export const request = <T = any>(options: RequestOptions): Promise<T> => {
  return new Promise((resolve, reject) => {
    const userStore = useUserStore()
    const headers: any = {
      'content-type': 'application/json',
      ...options.header
    }

    // 如果有 token，添加到请求头
    if (userStore.token) {
      headers['Authorization'] = `Bearer ${userStore.token}`
    }

    // 设置超时时间（默认 30 秒）
    const timeout = options.timeout || 30000
    let timeoutId: any = null

    // 处理GET请求的查询参数
    let url = options.url
    let data = options.data

    if (options.method === 'GET' && data) {
      url = url + buildQueryString(data)
      data = undefined
    }

    const requestTask = uni.request({
      url: url,
      method: options.method || 'GET',
      data: data,
      header: headers,
      timeout: timeout,
      success: (res: any) => {
        if (timeoutId) clearTimeout(timeoutId)

        console.log('请求成功:', {
          url: options.url,
          statusCode: res.statusCode,
          response: res.data
        })

        // 处理所有 2xx 状态码
        if (res.statusCode >= 200 && res.statusCode < 300) {
          const response = res.data

          // 检查响应格式
          if (response && typeof response === 'object') {
            // 如果有 code 字段，检查是否成功
            if ('code' in response) {
              if (response.code === 0 || response.code === 200) {
                resolve(response.data)
              } else {
                reject(new Error(response.message || '请求失败'))
              }
            } else {
              // 如果没有 code 字段，直接返回响应
              resolve(response)
            }
          } else {
            resolve(response)
          }
        } else if (res.statusCode === 401) {
          // Token 过期，清除登录状态
          userStore.logout()
          reject(new Error('登录已过期，请重新登录'))
        } else if (res.statusCode === 404) {
          // 资源不存在
          reject(new Error('资源不存在'))
        } else {
          // 其他错误状态码
          const response = res.data
          console.error('请求错误:', {
            url: options.url,
            statusCode: res.statusCode,
            response
          })
          reject(new Error(response?.message || `请求失败 (${res.statusCode})`))
        }
      },
      fail: (err) => {
        if (timeoutId) clearTimeout(timeoutId)

        console.error('网络请求失败:', {
          url: options.url,
          error: err
        })
        reject(new Error(err?.errMsg || '网络请求失败'))
      }
    })

    // 手动设置超时处理
    timeoutId = setTimeout(() => {
      if (requestTask) {
        requestTask.abort?.()
      }
      reject(new Error('请求超时'))
    }, timeout)
  })
}
