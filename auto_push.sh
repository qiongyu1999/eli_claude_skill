#!/bin/bash

# 自动检测仓库是否创建并推送
REPO_URL="https://github.com/qiongyu1999/eli_claude_skill.git"
MAX_ATTEMPTS=30
ATTEMPT=0

echo "等待 GitHub 仓库创建..."
echo "如果还没有创建，请在浏览器中完成创建（页面应该已自动打开）"
echo ""

while [ $ATTEMPT -lt $MAX_ATTEMPTS ]; do
    # 尝试获取仓库信息
    HTTP_CODE=$(curl -s -o /dev/null -w "%{http_code}" https://github.com/qiongyu1999/eli_claude_skill)
    
    if [ "$HTTP_CODE" = "200" ]; then
        echo "✓ 检测到仓库已创建！"
        echo "正在推送代码..."
        cd ~/eli_claude_skill
        git push -u origin main
        if [ $? -eq 0 ]; then
            echo ""
            echo "✓ 成功推送到 GitHub！"
            echo "仓库地址: $REPO_URL"
            exit 0
        else
            echo "推送失败，请检查网络连接和 Git 配置"
            exit 1
        fi
    fi
    
    ATTEMPT=$((ATTEMPT + 1))
    echo "等待中... ($ATTEMPT/$MAX_ATTEMPTS)"
    sleep 2
done

echo "超时：未检测到仓库创建"
echo "请手动创建仓库后运行: cd ~/eli_claude_skill && git push -u origin main"
exit 1

