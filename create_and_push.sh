#!/bin/bash

# 创建 GitHub 仓库并推送代码
# 使用方法: ./create_and_push.sh YOUR_GITHUB_TOKEN

GITHUB_USER="qiongyu1999"
REPO_NAME="eli_claude_skill"
TOKEN=$1

if [ -z "$TOKEN" ]; then
    echo "错误: 请提供 GitHub Personal Access Token"
    echo "使用方法: $0 YOUR_GITHUB_TOKEN"
    echo ""
    echo "创建 Token 的步骤:"
    echo "1. 访问 https://github.com/settings/tokens"
    echo "2. 点击 'Generate new token (classic)'"
    echo "3. 选择 'repo' 权限"
    echo "4. 生成并复制 token"
    exit 1
fi

echo "正在创建 GitHub 仓库..."

# 创建仓库
curl -X POST \
  -H "Authorization: token $TOKEN" \
  -H "Accept: application/vnd.github.v3+json" \
  https://api.github.com/user/repos \
  -d "{\"name\":\"$REPO_NAME\",\"private\":false}" \
  2>&1

echo ""
echo "正在推送代码到 GitHub..."

# 推送代码
cd ~/eli_claude_skill
git push -u origin main

echo "完成！"
