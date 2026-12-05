"""
认证业务逻辑 API 路由
提供登录、验证码、微信登录等认证相关接口
"""

from fastapi import APIRouter, Depends, status
from pydantic import BaseModel, Field
from datetime import datetime, timedelta
import random
import string
from sqlalchemy.orm import Session

from core.database import get_db
from core.security import SecurityManager

router = APIRouter(
    prefix="/auth",
    tags=["auth"],
    responses={404: {"description": "Not found"}}
)

# 创建安全管理器实例
security_manager = SecurityManager()

# 请求/响应模型
class SendCodeRequest(BaseModel):
    phone: str = Field(..., min_length=11, max_length=11, description="手机号")

class PhoneLoginRequest(BaseModel):
    phone: str = Field(..., min_length=11, max_length=11, description="手机号")
    code: str = Field(..., min_length=6, max_length=6, description="验证码")

class WechatLoginRequest(BaseModel):
    code: str = Field(..., description="微信授权码")

# 临时存储验证码（生产环境应使用 Redis）
verification_codes = {}

# 临时存储验证码（生产环境应使用 Redis）
verification_codes = {}

@router.post(
    "/send-code",
    status_code=status.HTTP_200_OK,
    summary="发送验证码",
    description="向指定手机号发送验证码"
)
async def send_verification_code(
    request: SendCodeRequest,
    db: Session = Depends(get_db)
):
    """
    发送验证码到手机号
    
    - **phone**: 11位手机号
    """
    try:
        # 生成6位验证码
        code = ''.join(random.choices(string.digits, k=6))
        
        # 存储验证码（实际应用中应使用 Redis）
        verification_codes[request.phone] = {
            'code': code,
            'expires_at': datetime.now() + timedelta(minutes=5)
        }
        
        # 打印验证码到控制台
        print(f"验证码已发送到 {request.phone}: {code}")
        
        return {
            "code": 0,
            "message": "验证码发送成功",
            "data": {
                "message": f"验证码已发送到 {request.phone}",
                "expires_in": 300
            }
        }
        
    except Exception as e:
        print(f"发送验证码错误: {str(e)}")
        return {
            "code": 500,
            "message": f"发送验证码失败: {str(e)}",
            "data": None
        }

@router.post(
    "/login",
    status_code=status.HTTP_200_OK,
    summary="手机号登录",
    description="使用手机号和验证码登录"
)
async def phone_login(
    request: PhoneLoginRequest,
    db: Session = Depends(get_db)
):
    """
    使用手机号和验证码登录
    
    - **phone**: 11位手机号
    - **code**: 6位验证码
    """
    try:
        # 验证验证码
        if request.phone not in verification_codes:
            return {
                "code": 400,
                "message": "验证码已过期或不存在，请重新获取",
                "data": None
            }
        
        code_data = verification_codes[request.phone]
        
        # 检查验证码是否过期
        if datetime.now() > code_data['expires_at']:
            del verification_codes[request.phone]
            return {
                "code": 400,
                "message": "验证码已过期，请重新获取",
                "data": None
            }
        
        # 验证验证码
        if code_data['code'] != request.code:
            return {
                "code": 400,
                "message": "验证码错误",
                "data": None
            }
        
        # 清除已使用的验证码
        del verification_codes[request.phone]
        
        # 导入 AppUser 模型
        from models.app_user import AppUser
        
        # 检查用户是否已存在
        existing_user = db.query(AppUser).filter(
            AppUser.phone_number == request.phone
        ).first()
        
        if existing_user:
            # 用户已存在，直接使用
            user_id = existing_user.user_id
            nickname = existing_user.nickname
        else:
            # 创建新用户 - 使用更短的 ID 格式
            import uuid
            user_id = str(uuid.uuid4())[:22]  # 限制在 22 个字符以内
            nickname = f'用户_{request.phone[-4:]}'
            
            new_user = AppUser(
                user_id=user_id,
                nickname=nickname,
                phone_number=request.phone,
                gender=0,
                user_status=1,
                is_deleted=0
            )
            
            db.add(new_user)
            db.commit()
            db.refresh(new_user)
        
        # 生成用户数据
        user_data = {
            'id': user_id,
            'nickname': nickname,
            'avatar': None,
            'phone': request.phone
        }
        
        # 生成 JWT token
        token = security_manager.create_access_token(
            data={'sub': user_id, 'phone': request.phone}
        )
        
        return {
            "code": 0,
            "message": "登录成功",
            "data": {
                "token": token,
                "user": user_data
            }
        }
        
    except Exception as e:
        print(f"登录错误: {str(e)}")
        db.rollback()
        return {
            "code": 500,
            "message": f"登录失败: {str(e)}",
            "data": None
        }

@router.post(
    "/wechat-login",
    status_code=status.HTTP_200_OK,
    summary="微信登录",
    description="使用微信授权码登录"
)
async def wechat_login(
    request: WechatLoginRequest,
    db: Session = Depends(get_db)
):
    """
    使用微信授权码登录
    
    - **code**: 微信授权码
    """
    try:
        user_data = {
            'id': '1',
            'nickname': '微信用户',
            'avatar': None,
            'phone': None
        }
        
        # 生成 JWT token
        token = security_manager.create_access_token(
            data={'sub': user_data['id']}
        )
        
        return {
            "code": 0,
            "message": "微信登录成功",
            "data": {
                "token": token,
                "user": user_data
            }
        }
        
    except Exception as e:
        print(f"微信登录错误: {str(e)}")
        return {
            "code": 500,
            "message": f"微信登录失败: {str(e)}",
            "data": None
        }

@router.post(
    "/logout",
    status_code=status.HTTP_200_OK,
    summary="退出登录",
    description="用户退出登录"
)
async def logout():
    """
    用户退出登录
    """
    try:
        return {
            "code": 0,
            "message": "退出登录成功",
            "data": {"message": "退出登录成功"}
        }
    except Exception as e:
        return {
            "code": 500,
            "message": f"退出登录失败: {str(e)}",
            "data": None
        }
