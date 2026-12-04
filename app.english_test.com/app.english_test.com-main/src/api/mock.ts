/**
 * 模拟 API 服务
 * 用于开发和测试，当后端 API 不可用时使用
 */

// 模拟的验证码存储
const mockVerificationCodes: Record<string, string> = {
    '13800138000': '123456',
    '15900000000': '000000',
    '18600000000': '999999'
}

// 模拟的用户数据
const mockUsers: Record<string, any> = {
    '13800138000': {
        id: '1',
        phone: '13800138000',
        nickname: '测试用户1',
        avatar: ''
    },
    '15900000000': {
        id: '2',
        phone: '15900000000',
        nickname: '测试用户2',
        avatar: ''
    },
    '18600000000': {
        id: '3',
        phone: '18600000000',
        nickname: '测试用户3',
        avatar: ''
    }
}

/**
 * 模拟发送验证码
 */
export const mockSendVerificationCode = (phone: string): Promise<{ success: boolean; message: string }> => {
    return new Promise((resolve, reject) => {
        // 模拟网络延迟
        setTimeout(() => {
            if (mockVerificationCodes[phone]) {
                resolve({
                    success: true,
                    message: '验证码已发送'
                })
            } else {
                reject(new Error('该手机号未注册'))
            }
        }, 500)
    })
}

/**
 * 模拟登录
 */
export const mockLogin = (phone: string, code: string): Promise<{ token: string; user: any }> => {
    return new Promise((resolve, reject) => {
        // 模拟网络延迟
        setTimeout(() => {
            // 检查手机号是否存在
            if (!mockUsers[phone]) {
                reject(new Error('手机号不存在'))
                return
            }

            // 检查验证码是否正确
            if (mockVerificationCodes[phone] !== code) {
                reject(new Error('验证码错误'))
                return
            }

            // 返回模拟的登录结果
            resolve({
                token: `mock-token-${phone}-${Date.now()}`,
                user: mockUsers[phone]
            })
        }, 800)
    })
}

/**
 * 模拟微信登录
 */
export const mockWechatLogin = (code: string): Promise<{ token: string; user: any }> => {
    return new Promise((resolve, reject) => {
        // 模拟网络延迟
        setTimeout(() => {
            if (code) {
                resolve({
                    token: `mock-wechat-token-${Date.now()}`,
                    user: {
                        id: 'wechat-user',
                        phone: '',
                        nickname: '微信用户',
                        avatar: ''
                    }
                })
            } else {
                reject(new Error('微信登录失败'))
            }
        }, 800)
    })
}
