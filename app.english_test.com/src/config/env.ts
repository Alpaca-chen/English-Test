// 环境配置
export const ENV = {
  development: {
    BASE_API: 'http://localhost:8000',
    UPLOAD_URL: 'http://localhost:8000'
  },
  production: {
    BASE_API: 'https://api.english_test.com',
    UPLOAD_URL: 'https://api.english_test.com'
  }
}

// 当前环境 - 在小程序中默认使用development
const currentEnv = 'development'

// 导出当前环境的配置
export const config = ENV[currentEnv as keyof typeof ENV]
