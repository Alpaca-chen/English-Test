export * from './types'
export * from './user'
export * from './common'

// 统一导出所有 API
export const api = {
  user: require('./user').userApi,
  common: require('./common').commonApi
}

export default api 