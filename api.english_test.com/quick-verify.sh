#!/bin/bash

echo "========== 快速部署验证 =========="
echo ""

# 颜色定义
GREEN='\033[0;32m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# 1. 检查后端服务
echo "【1】检查后端服务..."
if ps aux | grep -v grep | grep 'python3 start.py' > /dev/null; then
    echo -e "${GREEN}✓ 后端服务正在运行${NC}"
else
    echo -e "${RED}✗ 后端服务未运行${NC}"
fi
echo ""

# 2. 检查后端端口
echo "【2】检查后端端口..."
if netstat -tlnp 2>/dev/null | grep ':8000 ' > /dev/null; then
    echo -e "${GREEN}✓ 后端监听 8000 端口${NC}"
else
    echo -e "${RED}✗ 后端未监听 8000 端口${NC}"
fi
echo ""

# 3. 测试本地 HTTP 连接
echo "【3】测试本地 HTTP 连接..."
if curl -s http://127.0.0.1:8000/api/v1/health > /dev/null 2>&1; then
    echo -e "${GREEN}✓ 本地 HTTP 连接成功${NC}"
    curl -s http://127.0.0.1:8000/api/v1/health | grep -o '"status":"[^"]*"'
else
    echo -e "${RED}✗ 本地 HTTP 连接失败${NC}"
fi
echo ""

# 4. 检查 Nginx 状态
echo "【4】检查 Nginx 状态..."
if systemctl is-active --quiet nginx; then
    echo -e "${GREEN}✓ Nginx 正在运行${NC}"
else
    echo -e "${RED}✗ Nginx 未运行${NC}"
fi
echo ""

# 5. 检查 Nginx 端口
echo "【5】检查 Nginx 端口..."
if netstat -tlnp 2>/dev/null | grep ':80 ' > /dev/null && netstat -tlnp 2>/dev/null | grep ':443 ' > /dev/null; then
    echo -e "${GREEN}✓ Nginx 监听 80 和 443 端口${NC}"
else
    echo -e "${RED}✗ Nginx 端口配置不完整${NC}"
fi
echo ""

# 6. 检查 Nginx 配置
echo "【6】检查 Nginx 配置..."
if nginx -t > /dev/null 2>&1; then
    echo -e "${GREEN}✓ Nginx 配置正确${NC}"
else
    echo -e "${RED}✗ Nginx 配置有错误${NC}"
    nginx -t
fi
echo ""

# 7. 测试通过 Nginx 的 HTTP 连接
echo "【7】测试通过 Nginx 的 HTTP 连接..."
if curl -s http://127.0.0.1/api/v1/health > /dev/null 2>&1; then
    echo -e "${GREEN}✓ 通过 Nginx 的 HTTP 连接成功${NC}"
else
    echo -e "${RED}✗ 通过 Nginx 的 HTTP 连接失败${NC}"
fi
echo ""

# 8. 检查 SSL 证书
echo "【8】检查 SSL 证书..."
if [ -f /var/www/api.english_test.com/certificate.pem ] && [ -f /var/www/api.english_test.com/private.key ]; then
    echo -e "${GREEN}✓ SSL 证书文件存在${NC}"
    echo "  证书有效期："
    openssl x509 -in /var/www/api.english_test.com/certificate.pem -noout -dates | sed 's/^/    /'
else
    echo -e "${RED}✗ SSL 证书文件不存在${NC}"
fi
echo ""

# 9. 测试通过 Nginx 的 HTTPS 连接
echo "【9】测试通过 Nginx 的 HTTPS 连接..."
if curl -k -s https://127.0.0.1/api/v1/health > /dev/null 2>&1; then
    echo -e "${GREEN}✓ 通过 Nginx 的 HTTPS 连接成功${NC}"
else
    echo -e "${RED}✗ 通过 Nginx 的 HTTPS 连接失败${NC}"
fi
echo ""

# 10. 检查 DNS 解析
echo "【10】检查 DNS 解析..."
DNS_RESULT=$(nslookup hellowordlearn.top 2>/dev/null | grep -A 1 "Name:" | tail -1 | awk '{print $2}')
if [ "$DNS_RESULT" = "47.95.68.167" ]; then
    echo -e "${GREEN}✓ DNS 解析正确 (hellowordlearn.top -> 47.95.68.167)${NC}"
else
    echo -e "${RED}✗ DNS 解析有问题${NC}"
fi
echo ""

# 11. 检查后端日志
echo "【11】后端日志（最后 3 行）"
echo "---"
tail -3 /var/www/api.english_test.com/api.log
echo "---"
echo ""

# 12. 检查 Nginx 访问日志
echo "【12】Nginx 访问日志（最后 3 行）"
echo "---"
tail -3 /var/log/nginx/hellowordlearn.top.access.log 2>/dev/null || echo "（暂无日志）"
echo "---"
echo ""

echo "========== 验证完成 =========="
echo ""
echo "如果所有项目都显示 ✓，说明部署成功！"
