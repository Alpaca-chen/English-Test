"""
Swagger API文档配置
根据数据库Schema自动生成

文档复杂度: medium
预计端点数量: 44
表分类数量: 2
"""

from typing import Dict, List, Any

# API文档基础信息
API_INFO = {
    "title": "word_learning_app API",
    "description": """
    根据数据库Schema自动生成的RESTful API
    
    ## 功能特点
    
    - 🔐 **JWT认证**: 支持Bearer Token认证
    - 📊 **数据验证**: 自动数据验证和序列化  
    - 🚀 **高性能**: 基于FastAPI异步框架
    - 📝 **自动文档**: 交互式API文档
    - 🛡️ **权限控制**: 基于角色的访问控制
    
    ## 数据库信息
    
    - 数据库: word_learning_app
    - 表数量: 11
    - 总字段数: 118
    
    ## API分类
    
    - **User Management**: admin_user, app_user, user_daily_statistics, user_study_record, user_vocabulary_bank
    - **Others**: daily_sentence, search_history, search_suggestion_log, study_plan, vocabulary_book, vocabulary_word
    
    """,
    "version": "1.0.0",
    "contact": {
        "name": "API Support",
        "email": "support@example.com"
    },
    "license": {
        "name": "MIT",
        "url": "https://opensource.org/licenses/MIT"
    }
}

# 标签元数据
TAGS_METADATA = [
    {
        "name": "User Management",
        "description": "Operations related to user management"
    },
    {
        "name": "Others",
        "description": "Operations related to others"
    },
]

# OpenAPI配置
OPENAPI_CONFIG = {
    "title": API_INFO["title"],
    "description": API_INFO["description"], 
    "version": API_INFO["version"],
    "contact": API_INFO["contact"],
    "license": API_INFO["license"],
    "tags": TAGS_METADATA,
    # OAuth2安全方案配置
    "components": {
        "securitySchemes": {
            "BearerAuth": {
                "type": "http",
                "scheme": "bearer",
                "bearerFormat": "JWT",
                "description": "JWT Token Authentication"
            },
            "ApiKeyAuth": {
                "type": "apiKey",
                "in": "header",
                "name": "X-API-Key",
                "description": "API Key Authentication"
            }
        }
    },
    "security": [
        {"BearerAuth": []},
        {"ApiKeyAuth": []}
    ],
    "servers": [
        {
            "url": "http://localhost:8000",
            "description": "Development server"
        },
        {
            "url": "https://api.example.com", 
            "description": "Production server"
        }
    ]
}

# 响应示例配置
RESPONSE_EXAMPLES = {
    "success": {
        "description": "Successful Response",
        "content": {
            "application/json": {
                "example": {
                    "success": True,
                    "code": "SUCCESS",
                    "message": "Operation completed successfully",
                    "data": {},
                    "timestamp": 1693231234
                }
            }
        }
    },
    "error": {
        "description": "Error Response",
        "content": {
            "application/json": {
                "example": {
                    "success": False,
                    "code": "ERROR",
                    "message": "Operation failed",
                    "data": None,
                    "timestamp": 1693231234
                }
            }
        }
    },
    "validation_error": {
        "description": "Validation Error",
        "content": {
            "application/json": {
                "example": {
                    "success": False,
                    "code": "VALIDATION_ERROR",
                    "message": "Validation failed",
                    "data": {
                        "field": "email",
                        "value": "invalid_email"
                    },
                    "timestamp": 1693231234
                }
            }
        }
    }
}

# 公共参数配置
COMMON_PARAMETERS = {
    "page": {
        "name": "page",
        "in": "query",
        "description": "Page number (1-based)",
        "required": False,
        "schema": {"type": "integer", "minimum": 1, "default": 1}
    },
    "size": {
        "name": "size", 
        "in": "query",
        "description": "Page size",
        "required": False,
        "schema": {"type": "integer", "minimum": 1, "maximum": 100, "default": 20}
    },
    "sort": {
        "name": "sort",
        "in": "query", 
        "description": "Sort field and direction (e.g., 'name:asc', 'created_at:desc')",
        "required": False,
        "schema": {"type": "string"}
    }
}


def get_openapi_config() -> Dict[str, Any]:
    """获取OpenAPI配置"""
    return OPENAPI_CONFIG


def get_swagger_ui_config() -> Dict[str, Any]:
    """获取Swagger UI配置"""
    return {
        "swagger_ui_parameters": {
            "deepLinking": True,
            "displayRequestDuration": True,
            "docExpansion": "none",
            "operationsSorter": "method",
            "filter": True,
            "tagsSorter": "alpha",
            "tryItOutEnabled": True,
            "persistAuthorization": True,
            "displayOperationId": False,
            "showMutatedRequest": True,
            "supportedSubmitMethods": ["get", "post", "put", "delete", "patch"],
            "oauth2RedirectUrl": None,
            "showCommonExtensions": True,
            "showExtensions": True
        }
    }


def get_redoc_config() -> Dict[str, Any]:
    """获取ReDoc配置"""
    return {
        "redoc_ui_parameters": {
            "expandResponses": "200,201",
            "hideDownloadButton": False,
            "hideHostname": False,
            "hideLoading": False,
            "menuToggle": True,
            "nativeScrollbars": False,
            "noAutoAuth": False,
            "pathInMiddlePanel": True,
            "requiredPropsFirst": True,
            "scrollYOffset": 0,
            "showExtensions": True,
            "sortPropsAlphabetically": True,
            "suppressWarnings": False,
            "untrustedSpec": False
        }
    }


# 导出主要组件
__all__ = [
    "API_INFO",
    "TAGS_METADATA", 
    "OPENAPI_CONFIG",
    "RESPONSE_EXAMPLES",
    "COMMON_PARAMETERS",
    "get_openapi_config",
    "get_swagger_ui_config", 
    "get_redoc_config"
]
