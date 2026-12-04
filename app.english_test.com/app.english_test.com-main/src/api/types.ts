// API 返回数据的通用格式
export interface ApiResponse<T = any> {
  code: number;
  message: string;
  data: T;
}

// 分页请求参数
export interface PageParams {
  page: number;
  pageSize: number;
}

// 分页响应数据
export interface PageResult<T> {
  list: T[];
  total: number;
  page: number;
  pageSize: number;
}

// 用户信息接口
export interface UserInfo {
  id: string;
  nickname: string;
  avatar: string;
  phone?: string;
  email?: string;
}

// 登录参数
export interface LoginParams {
  username: string;
  password: string;
} 