# 登录页面

## 概述

登录页面是用户进入应用的第一个界面。它提供手机号和验证码的登录方式，支持获取验证码、输入验证、以及微信登录等其他登录方式。

## 文件结构

```
src/pages/login/
├── index.vue              # 登录页面主组件
├── README.md              # 本文件
└── __tests__/
    └── login.spec.ts      # 登录页面属性测试
```

## 功能特性

### 1. 手机号登录
- 输入 11 位手机号
- 获取验证码（支持倒计时）
- 输入 6 位验证码
- 点击登录按钮完成登录

### 2. 表单验证
- 手机号格式验证（11 位数字）
- 验证码格式验证（6 位数字）
- 非数字字符自动过滤
- 实时按钮启用/禁用状态

### 3. 用户反馈
- 获取验证码后显示倒计时
- 登录时显示加载状态
- 错误信息提示
- 成功登录后跳转到首页

### 4. 其他登录方式
- 微信登录支持
- 可扩展的登录方式

## 组件 Props 和 Events

### 状态变量

| 变量名 | 类型 | 说明 |
|--------|------|------|
| `form.phone` | string | 用户输入的手机号 |
| `form.code` | string | 用户输入的验证码 |
| `codeLoading` | boolean | 获取验证码加载状态 |
| `loginLoading` | boolean | 登录加载状态 |
| `error` | string | 错误信息 |
| `countdown` | number | 倒计时秒数 |

### 计算属性

| 属性名 | 说明 |
|--------|------|
| `canGetCode` | 是否可以获取验证码（手机号有效且倒计时为 0） |
| `canLogin` | 是否可以登录（手机号和验证码都有效） |
| `codeButtonText` | 获取验证码按钮文本 |

### 方法

| 方法名 | 说明 |
|--------|------|
| `handlePhoneInput()` | 处理手机号输入，过滤非数字字符 |
| `handleCodeInput()` | 处理验证码输入，过滤非数字字符 |
| `getVerificationCode()` | 获取验证码，启动倒计时 |
| `handleLogin()` | 执行登录操作 |
| `handleWechatLogin()` | 执行微信登录 |
| `startCountdown()` | 启动倒计时计时器 |

## API 接口

### 获取验证码
```typescript
POST /api/auth/send-code
Request: { phone: string }
Response: { success: boolean; message: string }
```

### 登录
```typescript
POST /api/auth/login
Request: { phone: string; code: string }
Response: { success: boolean; token: string; user: UserInfo }
```

### 微信登录
```typescript
POST /api/auth/wechat-login
Request: { code: string }
Response: { success: boolean; token: string; user: UserInfo }
```

## 样式

页面使用以下样式特性：

- **背景**: 蓝色渐变背景（#667eea 到 #764ba2）
- **卡片**: 白色圆角卡片容器
- **按钮**: 蓝色主按钮（#4a90e2）
- **输入框**: 灰色边框输入框
- **文本**: 蓝色标签和黑色标题

## 测试

运行属性基础测试：

```bash
npm run test
```

测试文件位置：`src/pages/login/__tests__/login.spec.ts`

测试覆盖以下属性：
1. 有效手机号启用获取验证码按钮
2. 无效手机号禁用获取验证码按钮
3. 手机号输入过滤非数字字符
4. 有效验证码启用登录按钮
5. 无效验证码禁用登录按钮
6. 验证码输入过滤非数字字符
7. 获取验证码后启动倒计时
8. 登录请求时显示加载状态
9. 有效凭证成功登录
10. 微信登录调用正确接口

## 使用示例

### 基本使用

登录页面已配置为应用的入口页面，用户访问应用时会自动跳转到登录页面。

### 手动导航到登录页面

```typescript
uni.navigateTo({
  url: '/pages/login/index'
})
```

### 从登录页面跳转到首页

登录成功后，页面会自动调用 `uni.reLaunch()` 跳转到首页：

```typescript
uni.reLaunch({
  url: '/pages/home/index'
})
```

## 错误处理

页面处理以下错误情况：

| 错误类型 | 处理方式 |
|---------|---------|
| 手机号格式错误 | 禁用获取验证码按钮 |
| 验证码格式错误 | 禁用登录按钮 |
| 获取验证码失败 | 显示错误提示 |
| 登录失败 | 显示错误提示，保留用户输入 |
| 微信登录失败 | 显示错误提示 |

## 扩展

### 添加新的登录方式

1. 在 `src/api/user.ts` 中添加新的 API 函数
2. 在登录页面中添加新的登录按钮
3. 实现对应的处理函数

### 自定义样式

修改 `<style scoped lang="scss">` 部分的样式变量：

- 背景颜色：修改 `background` 属性
- 按钮颜色：修改 `.login-btn` 的 `background` 属性
- 字体大小：修改各个 `font-size` 属性

## 注意事项

1. 登录页面隐藏了导航栏（`navigationBarHidden: true`）
2. 手机号和验证码输入框自动过滤非数字字符
3. 登录成功后会清除登录页面的历史记录（使用 `reLaunch`）
4. 微信登录需要在小程序配置中启用微信登录权限
