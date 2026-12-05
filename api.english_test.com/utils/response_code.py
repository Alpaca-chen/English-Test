"""
响应状态码定义
定义应用中使用的所有响应状态码和消息
"""

from enum import Enum
from typing import Dict, Any, Optional
from dataclasses import dataclass


class ResponseCode(Enum):
    """响应状态码枚举"""
    
    # ========== 成功状态码 (2xx) ==========
    SUCCESS = (200, "操作成功")
    CREATED = (201, "创建成功")  
    ACCEPTED = (202, "请求已接受")
    NO_CONTENT = (204, "无内容")
    
    # ========== 客户端错误 (4xx) ==========
    BAD_REQUEST = (400, "请求参数错误")
    UNAUTHORIZED = (401, "未认证")
    FORBIDDEN = (403, "无权限访问")
    NOT_FOUND = (404, "资源不存在")
    METHOD_NOT_ALLOWED = (405, "请求方法不允许")
    CONFLICT = (409, "资源冲突")
    UNPROCESSABLE_ENTITY = (422, "数据验证失败")
    TOO_MANY_REQUESTS = (429, "请求过于频繁")
    
    # ========== 服务端错误 (5xx) ==========
    INTERNAL_ERROR = (500, "内部服务器错误")
    NOT_IMPLEMENTED = (501, "功能未实现") 
    BAD_GATEWAY = (502, "网关错误")
    SERVICE_UNAVAILABLE = (503, "服务不可用")
    GATEWAY_TIMEOUT = (504, "网关超时")
    
    # ========== 业务状态码 (自定义) ==========
    # 认证相关
    LOGIN_SUCCESS = (1001, "登录成功")
    LOGIN_FAILED = (1002, "登录失败")
    TOKEN_EXPIRED = (1003, "令牌已过期")
    INVALID_TOKEN = (1004, "无效令牌")
    PASSWORD_INCORRECT = (1005, "密码错误")
    ACCOUNT_LOCKED = (1006, "账户已锁定")
    ACCOUNT_DISABLED = (1007, "账户已禁用")
    BUSINESS_ERROR = (1008, "业务错误")

    # 用户相关
    USER_NOT_EXISTS = (2001, "用户不存在")
    USER_ALREADY_EXISTS = (2002, "用户已存在")
    USERNAME_TAKEN = (2003, "用户名已被占用")
    EMAIL_TAKEN = (2004, "邮箱已被占用")
    PHONE_TAKEN = (2005, "手机号已被占用")
    INVALID_USER_DATA = (2006, "用户数据无效")
    
    # 权限相关
    INSUFFICIENT_PERMISSIONS = (3001, "权限不足")
    ROLE_NOT_EXISTS = (3002, "角色不存在")
    PERMISSION_DENIED = (3003, "操作被拒绝")
    ACCESS_DENIED = (3004, "访问被拒绝")
    
    # 数据相关
    DATA_NOT_FOUND = (4001, "数据不存在")
    DATA_ALREADY_EXISTS = (4002, "数据已存在")
    DATA_VALIDATION_ERROR = (4003, "数据验证失败")
    DATA_INTEGRITY_ERROR = (4004, "数据完整性错误")
    DATABASE_ERROR = (4005, "数据库操作失败")
    
    # 文件相关
    FILE_NOT_FOUND = (5001, "文件不存在")
    FILE_UPLOAD_ERROR = (5002, "文件上传失败")
    FILE_TYPE_NOT_ALLOWED = (5003, "文件类型不允许")
    FILE_SIZE_EXCEEDED = (5004, "文件大小超限")
    FILE_PROCESSING_ERROR = (5005, "文件处理失败")
    
    # 外部服务相关
    EXTERNAL_SERVICE_ERROR = (6001, "外部服务错误")
    API_REQUEST_FAILED = (6002, "API请求失败")
    THIRD_PARTY_ERROR = (6003, "第三方服务错误")
    NETWORK_ERROR = (6004, "网络连接错误")
    
    # 系统相关
    SYSTEM_MAINTENANCE = (7001, "系统维护中")
    FEATURE_DISABLED = (7002, "功能已禁用")
    RATE_LIMIT_EXCEEDED = (7003, "访问频率超限")
    RESOURCE_EXHAUSTED = (7004, "资源已耗尽")
    
    def __init__(self, code: int, message: str):
        self.code = code
        self.message = message
    
    @property
    def is_success(self) -> bool:
        """判断是否为成功状态码"""
        return 200 <= self.code < 300
    
    @property
    def is_client_error(self) -> bool:
        """判断是否为客户端错误"""
        return 400 <= self.code < 500
    
    @property
    def is_server_error(self) -> bool:
        """判断是否为服务端错误"""
        return 500 <= self.code < 600
    
    @property
    def is_business_error(self) -> bool:
        """判断是否为业务错误"""
        return self.code >= 1000


@dataclass
class ResponseStatus:
    """响应状态信息"""
    code: int
    message: str
    success: bool = True
    
    @classmethod
    def from_response_code(cls, response_code: ResponseCode) -> "ResponseStatus":
        """从响应码创建状态信息"""
        return cls(
            code=response_code.code,
            message=response_code.message,
            success=response_code.is_success
        )


class ResponseCodeManager:
    """响应码管理器"""
    
    @staticmethod
    def get_by_code(code: int) -> Optional[ResponseCode]:
        """根据状态码获取响应码枚举"""
        for response_code in ResponseCode:
            if response_code.code == code:
                return response_code
        return None
    
    @staticmethod
    def get_success_codes() -> Dict[int, str]:
        """获取所有成功状态码"""
        return {
            rc.code: rc.message 
            for rc in ResponseCode 
            if rc.is_success
        }
    
    @staticmethod
    def get_error_codes() -> Dict[int, str]:
        """获取所有错误状态码"""
        return {
            rc.code: rc.message 
            for rc in ResponseCode 
            if not rc.is_success
        }
    
    @staticmethod
    def get_business_codes() -> Dict[int, str]:
        """获取所有业务状态码"""
        return {
            rc.code: rc.message 
            for rc in ResponseCode 
            if rc.is_business_error
        }
    
    @staticmethod
    def get_http_status_codes() -> Dict[int, str]:
        """获取所有HTTP状态码"""
        return {
            rc.code: rc.message 
            for rc in ResponseCode 
            if not rc.is_business_error
        }

class BusinessCode:
    SUCCESS = 200
    FAILURE = 500
    NOT_FOUND = 404

# ========== 常用状态码快捷访问 ==========

# 成功状态码
OK = ResponseCode.SUCCESS
CREATED = ResponseCode.CREATED
NO_CONTENT = ResponseCode.NO_CONTENT

# 客户端错误
BAD_REQUEST = ResponseCode.BAD_REQUEST
UNAUTHORIZED = ResponseCode.UNAUTHORIZED
FORBIDDEN = ResponseCode.FORBIDDEN
NOT_FOUND = ResponseCode.NOT_FOUND
CONFLICT = ResponseCode.CONFLICT
VALIDATION_ERROR = ResponseCode.UNPROCESSABLE_ENTITY
RATE_LIMITED = ResponseCode.TOO_MANY_REQUESTS

# 服务端错误
INTERNAL_ERROR = ResponseCode.INTERNAL_ERROR
SERVICE_UNAVAILABLE = ResponseCode.SERVICE_UNAVAILABLE

# 业务错误
LOGIN_FAILED = ResponseCode.LOGIN_FAILED
TOKEN_EXPIRED = ResponseCode.TOKEN_EXPIRED
USER_NOT_EXISTS = ResponseCode.USER_NOT_EXISTS
PERMISSION_DENIED = ResponseCode.PERMISSION_DENIED
DATA_NOT_FOUND = ResponseCode.DATA_NOT_FOUND


# ========== 响应码分组 ==========

class ResponseCodeGroups:
    """响应码分组"""
    
    AUTH_CODES = [
        ResponseCode.LOGIN_SUCCESS,
        ResponseCode.LOGIN_FAILED,
        ResponseCode.TOKEN_EXPIRED,
        ResponseCode.INVALID_TOKEN,
        ResponseCode.PASSWORD_INCORRECT,
        ResponseCode.ACCOUNT_LOCKED,
        ResponseCode.ACCOUNT_DISABLED,
    ]
    
    USER_CODES = [
        ResponseCode.USER_NOT_EXISTS,
        ResponseCode.USER_ALREADY_EXISTS,
        ResponseCode.USERNAME_TAKEN,
        ResponseCode.EMAIL_TAKEN,
        ResponseCode.PHONE_TAKEN,
        ResponseCode.INVALID_USER_DATA,
    ]
    
    PERMISSION_CODES = [
        ResponseCode.INSUFFICIENT_PERMISSIONS,
        ResponseCode.ROLE_NOT_EXISTS,
        ResponseCode.PERMISSION_DENIED,
        ResponseCode.ACCESS_DENIED,
    ]
    
    DATA_CODES = [
        ResponseCode.DATA_NOT_FOUND,
        ResponseCode.DATA_ALREADY_EXISTS,
        ResponseCode.DATA_VALIDATION_ERROR,
        ResponseCode.DATA_INTEGRITY_ERROR,
        ResponseCode.DATABASE_ERROR,
    ]
    
    FILE_CODES = [
        ResponseCode.FILE_NOT_FOUND,
        ResponseCode.FILE_UPLOAD_ERROR,
        ResponseCode.FILE_TYPE_NOT_ALLOWED,
        ResponseCode.FILE_SIZE_EXCEEDED,
        ResponseCode.FILE_PROCESSING_ERROR,
    ]


# ========== 工具函数 ==========

def create_response_status(
    code: ResponseCode,
    custom_message: Optional[str] = None
) -> ResponseStatus:
    """
    创建响应状态
    
    Args:
        code: 响应码
        custom_message: 自定义消息
        
    Returns:
        ResponseStatus: 响应状态对象
    """
    return ResponseStatus(
        code=code.code,
        message=custom_message or code.message,
        success=code.is_success
    )


def get_http_status_from_code(response_code: ResponseCode) -> int:
    """
    从响应码获取对应的HTTP状态码
    
    Args:
        response_code: 响应码
        
    Returns:
        int: HTTP状态码
    """
    if response_code.is_success:
        return response_code.code if response_code.code < 300 else 200
    elif response_code.is_business_error:
        # 业务错误通常映射为400
        if response_code in ResponseCodeGroups.AUTH_CODES:
            return 401
        elif response_code in ResponseCodeGroups.PERMISSION_CODES:
            return 403
        elif response_code in [ResponseCode.DATA_NOT_FOUND, ResponseCode.USER_NOT_EXISTS]:
            return 404
        elif response_code in [ResponseCode.DATA_ALREADY_EXISTS, ResponseCode.USER_ALREADY_EXISTS]:
            return 409
        else:
            return 400
    else:
        return response_code.code


# 导出主要组件
__all__ = [
    "ResponseCode",
    "ResponseStatus", 
    "ResponseCodeManager",
    "ResponseCodeGroups",
    "create_response_status",
    "get_http_status_from_code",
    
    # 常用状态码
    "OK",
    "CREATED",
    "NO_CONTENT", 
    "BAD_REQUEST",
    "UNAUTHORIZED",
    "FORBIDDEN",
    "NOT_FOUND",
    "CONFLICT",
    "VALIDATION_ERROR",
    "RATE_LIMITED",
    "INTERNAL_ERROR",
    "SERVICE_UNAVAILABLE",
    "LOGIN_FAILED",
    "TOKEN_EXPIRED",
    "USER_NOT_EXISTS",
    "PERMISSION_DENIED",
    "DATA_NOT_FOUND"
]
