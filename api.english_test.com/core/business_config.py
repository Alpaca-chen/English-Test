"""
业务逻辑配置
根据数据库Schema自动生成的业务规则和验证配置

表数量: 11
验证规则总数: 118
"""

from typing import Dict, List, Any, Optional
from enum import Enum
import re
from datetime import datetime

from pydantic import BaseModel, validator


class BusinessRuleType(Enum):
    """业务规则类型"""
    VALIDATION = "validation"
    RELATIONSHIP = "relationship"
    WORKFLOW = "workflow"
    AUDIT = "audit"


class ValidationRule(BaseModel):
    """验证规则模型"""
    field_name: str
    rule_type: str
    rule_value: Any
    error_message: str


class BusinessRuleRegistry:
    """业务规则注册表"""
    
    def __init__(self):
        # 从分析结果初始化规则
        self.validation_rules = {"admin_user": {"admin_id": {"required": True, "unique": False}, "username": {"required": True, "unique": False}, "password_hash": {"required": True, "unique": False, "min_length": 8, "pattern": "^(?=.*[a-z])(?=.*[A-Z])(?=.*\\d)(?=.*[@$!%*?&])[A-Za-z\\d@$!%*?&]"}, "real_name": {"required": False, "unique": False}, "status": {"required": True, "unique": False}, "is_deleted": {"required": True, "unique": False}, "gmt_create": {"required": True, "unique": False}, "gmt_modified": {"required": True, "unique": False}}, "app_user": {"user_id": {"required": True, "unique": False}, "nickname": {"required": True, "unique": False}, "avatar_url": {"required": False, "unique": False, "format": "url"}, "gender": {"required": True, "unique": False}, "wx_openid": {"required": False, "unique": False}, "phone_number": {"required": False, "unique": False, "format": "phone", "pattern": "^1[3-9]\\d{9}$"}, "total_learned_words": {"required": True, "unique": False}, "user_status": {"required": True, "unique": False}, "is_deleted": {"required": True, "unique": False}, "register_time": {"required": True, "unique": False}, "gmt_create": {"required": True, "unique": False}, "gmt_modified": {"required": True, "unique": False}}, "daily_sentence": {"sentence_id": {"required": True, "unique": False}, "english_text": {"required": True, "unique": False}, "chinese_translation": {"required": True, "unique": False}, "sentence_date": {"required": True, "unique": False}, "is_published": {"required": True, "unique": False}, "is_deleted": {"required": True, "unique": False}, "create_time": {"required": True, "unique": False}, "update_time": {"required": True, "unique": False}}, "search_history": {"search_id": {"required": True, "unique": False}, "user_id": {"required": True, "unique": False}, "is_from_suggestion": {"required": True, "unique": False}, "suggested_word_id": {"required": False, "unique": False}, "search_result_count": {"required": True, "unique": False}, "is_deleted": {"required": True, "unique": False}, "gmt_create": {"required": True, "unique": False}, "gmt_modified": {"required": True, "unique": False}}, "search_suggestion_log": {"log_id": {"required": True, "unique": False}, "user_id": {"required": True, "unique": False}, "word_id": {"required": True, "unique": False}, "input_keyword": {"required": True, "unique": False}, "suggested_word": {"required": True, "unique": False}, "suggestion_rank": {"required": True, "unique": False}, "is_clicked": {"required": True, "unique": False}, "is_deleted": {"required": True, "unique": False}, "gmt_create": {"required": True, "unique": False}, "gmt_modified": {"required": True, "unique": False}}, "study_plan": {"plan_id": {"required": True, "unique": False}, "user_id": {"required": True, "unique": False}, "plan_name": {"required": True, "unique": False}, "book_id": {"required": True, "unique": False}, "word_count": {"required": True, "unique": False}, "daily_words": {"required": True, "unique": False}, "learned_words": {"required": True, "unique": False}, "is_active": {"required": True, "unique": False}, "start_date": {"required": False, "unique": False}, "end_date": {"required": False, "unique": False}, "plan_status": {"required": True, "unique": False}, "is_deleted": {"required": True, "unique": False}, "gmt_create": {"required": True, "unique": False}, "gmt_modified": {"required": True, "unique": False}}, "user_daily_statistics": {"stat_id": {"required": True, "unique": False}, "user_id": {"required": True, "unique": False}, "stat_date": {"required": True, "unique": False}, "new_learned_words": {"required": True, "unique": False}, "tested_words": {"required": True, "unique": False}, "correct_count": {"required": True, "unique": False}, "error_count": {"required": True, "unique": False}, "book_id": {"required": True, "unique": False}, "is_deleted": {"required": True, "unique": False}, "gmt_create": {"required": True, "unique": False}, "gmt_modified": {"required": True, "unique": False}}, "user_study_record": {"record_id": {"required": True, "unique": False}, "user_id": {"required": True, "unique": False}, "plan_id": {"required": False, "unique": False}, "book_id": {"required": True, "unique": False}, "word_learn_count": {"required": True, "unique": False}, "study_date": {"required": True, "unique": False}, "study_type": {"required": True, "unique": False}, "study_result": {"required": True, "unique": False}, "is_mastered": {"required": True, "unique": False}, "is_deleted": {"required": True, "unique": False}, "gmt_create": {"required": True, "unique": False}, "gmt_modified": {"required": True, "unique": False}}, "user_vocabulary_bank": {"bank_id": {"required": True, "unique": False}, "user_id": {"required": True, "unique": False}, "book_id": {"required": True, "unique": False}, "word_id": {"required": True, "unique": False}, "add_time": {"required": True, "unique": False}, "mastery_level": {"required": True, "unique": False}, "error_count": {"required": True, "unique": False}, "is_deleted": {"required": True, "unique": False}, "gmt_create": {"required": True, "unique": False}, "gmt_modified": {"required": True, "unique": False}}, "vocabulary_book": {"book_id": {"required": True, "unique": False}, "book_name": {"required": True, "unique": False}, "cover_image": {"required": False, "unique": False}, "word_count": {"required": True, "unique": False}, "study_count": {"required": True, "unique": False}, "status": {"required": True, "unique": False}, "is_deleted": {"required": True, "unique": False}, "gmt_create": {"required": True, "unique": False}, "gmt_modified": {"required": True, "unique": False}}, "vocabulary_word": {"word_id": {"required": True, "unique": False}, "book_id": {"required": True, "unique": False}, "english_word": {"required": True, "unique": False}, "phonetic_us": {"required": False, "unique": False, "format": "phone", "pattern": "^1[3-9]\\d{9}$"}, "phonetic_uk": {"required": False, "unique": False, "format": "phone", "pattern": "^1[3-9]\\d{9}$"}, "chinese_meaning": {"required": True, "unique": False}, "word_image": {"required": False, "unique": False}, "example_sentence": {"required": False, "unique": False}, "example_translation": {"required": False, "unique": False}, "word_type": {"required": False, "unique": False}, "word_root": {"required": False, "unique": False}, "english_derivative": {"required": False, "unique": False}, "study_count": {"required": True, "unique": False}, "is_deleted": {"required": True, "unique": False}, "gmt_create": {"required": True, "unique": False}, "gmt_modified": {"required": True, "unique": False}}}
        self.relationship_rules = {}
        self.business_rules = {"admin_user": {"soft_delete": True, "delete_strategy": "mark_deleted", "status_management": True, "default_status": "active"}, "app_user": {"soft_delete": True, "delete_strategy": "mark_deleted", "status_management": True, "default_status": "active"}, "daily_sentence": {"soft_delete": True, "delete_strategy": "mark_deleted"}, "search_history": {"soft_delete": True, "delete_strategy": "mark_deleted"}, "search_suggestion_log": {"soft_delete": True, "delete_strategy": "mark_deleted"}, "study_plan": {"soft_delete": True, "delete_strategy": "mark_deleted", "status_management": True, "default_status": "active"}, "user_daily_statistics": {"soft_delete": True, "delete_strategy": "mark_deleted"}, "user_study_record": {"soft_delete": True, "delete_strategy": "mark_deleted"}, "user_vocabulary_bank": {"soft_delete": True, "delete_strategy": "mark_deleted"}, "vocabulary_book": {"soft_delete": True, "delete_strategy": "mark_deleted", "status_management": True, "default_status": "active"}, "vocabulary_word": {"soft_delete": True, "delete_strategy": "mark_deleted"}}
    
    def get_validation_rules(self, table_name: str, field_name: str) -> Dict[str, Any]:
        """获取字段验证规则"""
        return self.validation_rules.get(table_name, {}).get(field_name, {})
    
    def validate_field(self, table_name: str, field_name: str, value: Any) -> tuple[bool, str]:
        """验证字段值"""
        rules = self.get_validation_rules(table_name, field_name)
        
        # 必填验证
        if rules.get("required") and (value is None or value == ""):
            return False, f"{field_name} is required"
        
        # 格式验证
        if "pattern" in rules and value:
            pattern = rules["pattern"]
            if not re.match(pattern, str(value)):
                return False, f"{field_name} format is invalid"
        
        # 长度验证
        if "min_length" in rules and value and len(str(value)) < rules["min_length"]:
            return False, f"{field_name} must be at least {rules['min_length']} characters"
        
        if "max_length" in rules and value and len(str(value)) > rules["max_length"]:
            return False, f"{field_name} must not exceed {rules['max_length']} characters"
        
        # 数值验证
        if "minimum" in rules and value is not None and float(value) < rules["minimum"]:
            return False, f"{field_name} must be at least {rules['minimum']}"
        
        if "maximum" in rules and value is not None and float(value) > rules["maximum"]:
            return False, f"{field_name} must not exceed {rules['maximum']}"
        
        return True, ""
    
    def check_business_rule(self, table_name: str, rule_name: str, data: Dict) -> tuple[bool, str]:
        """检查业务规则"""
        table_rules = self.business_rules.get(table_name, {})
        
        if rule_name not in table_rules:
            return True, ""
        
        # 软删除规则检查
        if rule_name == "soft_delete" and table_rules.get("soft_delete"):
            if "deleted_at" in data and data["deleted_at"] is not None:
                return False, "Cannot modify deleted record"
        
        # 状态管理规则检查
        if rule_name == "status_management" and table_rules.get("status_management"):
            status = data.get("status")
            if status and status not in ["active", "inactive", "pending", "deleted"]:
                return False, "Invalid status value"
        
        return True, ""
    
    def apply_auto_rules(self, table_name: str, data: Dict, operation: str) -> Dict:
        """应用自动规则"""
        table_rules = self.business_rules.get(table_name, {})
        
        # 自动时间戳
        if table_rules.get("auto_timestamps"):
            current_time = datetime.now()
            if operation == "create":
                data["created_at"] = current_time
            if operation in ["create", "update"]:
                data["updated_at"] = current_time
        
        # 默认状态
        if table_rules.get("status_management") and operation == "create":
            if "status" not in data:
                data["status"] = table_rules.get("default_status", "active")
        
        return data


# 创建业务规则注册表实例
business_rules = BusinessRuleRegistry()

# 常用验证函数
def validate_email(email: str) -> bool:
    """验证邮箱格式"""
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z](2,)$"
    return bool(re.match(pattern, email))

def validate_phone(phone: str) -> bool:
    """验证手机号格式"""
    pattern = r"^1[3-9]\d9$"
    return bool(re.match(pattern, phone))

def validate_password_strength(password: str) -> tuple[bool, str]:
    """验证密码强度"""
    if len(password) < 8:
        return False, "Password must be at least 8 characters long"
    
    if not re.search(r"[a-z]", password):
        return False, "Password must contain lowercase letters"
    
    if not re.search(r"[A-Z]", password):
        return False, "Password must contain uppercase letters"  
    
    if not re.search(r"\d", password):
        return False, "Password must contain numbers"
    
    if not re.search(r"[@$!%*?&]", password):
        return False, "Password must contain special characters"
    
    return True, ""


# 导出主要组件
__all__ = [
    "BusinessRuleType",
    "ValidationRule", 
    "BusinessRuleRegistry",
    "business_rules",
    "validate_email",
    "validate_phone",
    "validate_password_strength"
]
