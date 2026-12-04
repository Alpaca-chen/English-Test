import { request } from '@/utils/request'
import { config } from '@/config/env'
import { useUserStore } from '@/stores/user'

// 登录请求接口
export interface PhoneLoginRequest {
  phone: string
  code: string
}

export interface WechatLoginRequest {
  code: string
}

// 用户信息接口
export interface UserInfo {
  id: string
  nickname: string
  avatar?: string
  phone?: string
  email?: string
}

// 登录响应接口
export interface LoginResponse {
  token: string
  user: UserInfo
}

// 验证码响应接口
export interface VerificationCodeResponse {
  message: string
  expires_in: number
}

export const userApi = {
  // 发送验证码
  sendVerificationCode: (phone: string) =>
    request<VerificationCodeResponse>({
      url: `${config.BASE_API}/api/v1/auth/send-code`,
      method: 'POST',
      data: { phone }
    }),

  // 手机号登录
  phoneLogin: (data: PhoneLoginRequest) =>
    request<LoginResponse>({
      url: `${config.BASE_API}/api/v1/auth/login`,
      method: 'POST',
      data
    }),

  // 微信登录
  wechatLogin: (data: WechatLoginRequest) =>
    request<LoginResponse>({
      url: `${config.BASE_API}/api/v1/auth/wechat-login`,
      method: 'POST',
      data
    }),

  // 获取用户信息
  getUserInfo: () =>
    request<UserInfo>({
      url: `${config.BASE_API}/api/v1/app_users/me`,
      method: 'GET'
    }),

  // 更新用户信息
  updateUserInfo: (data: Partial<UserInfo>) =>
    request<UserInfo>({
      url: `${config.BASE_API}/api/v1/app_users/me`,
      method: 'PUT',
      data
    }),

  // 退出登录
  logout: () =>
    request({
      url: `${config.BASE_API}/api/v1/auth/logout`,
      method: 'POST'
    })
}

// 导出 API 对象
export default userApi
