"""
业务逻辑API包
此目录用于存放复杂的业务逻辑接口

目录说明：
- api/basic/     - 基础CRUD接口（模板生成，可覆盖）
- api/business/  - 业务逻辑接口（用户编写/AI生成，不覆盖）

使用说明：
1. 基础CRUD接口由模板自动生成，放在 api/basic/ 目录下
2. 复杂业务逻辑接口由用户编写或AI生成，放在此目录下
3. 业务逻辑接口可以调用 services/ 目录下的服务层代码
4. 此目录下的代码不会被重新生成时覆盖

示例文件结构：
- course_business.py      # 课程相关业务逻辑接口
- student_business.py     # 学生相关业务逻辑接口  
- enrollment.py           # 选课流程相关接口
"""

# 业务逻辑路由注册函数
def register_business_routes(app):
    """
    注册所有业务逻辑路由
    此函数可以在主应用中调用来自动注册业务路由
    """
    import os
    from importlib import import_module
    from pathlib import Path
    
    # 获取当前目录下的所有Python文件
    current_dir = Path(__file__).parent
    for file_path in current_dir.glob("*.py"):
        if file_path.name.startswith("__") or file_path.name == "register_routes.py":
            continue
            
        try:
            # 动态导入模块
            module_name = file_path.stem
            module = import_module(f"api.business.{module_name}")
            
            # 如果模块有router属性，则注册路由
            if hasattr(module, "router"):
                app.include_router(module.router, prefix="/api/v1")
                print(f"✅ 注册业务路由: {module_name}")
                
        except Exception as e:
            print(f"⚠️ 注册业务路由失败 {module_name}: {e}")
