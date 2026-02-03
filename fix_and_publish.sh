#!/bin/bash

# AutoHelper 发布环境修复脚本

echo "AutoHelper 发布环境修复脚本"
echo "========================="

# 添加 Homebrew 路径到当前会话
export PATH="/opt/homebrew/bin:$PATH"

# 验证 gh 命令是否可用
if command -v gh &> /dev/null; then
    echo "✓ GitHub CLI 已找到: $(which gh)"
else
    echo "✗ GitHub CLI 仍然不可用，请检查 Homebrew 安装"
    exit 1
fi

# 检查认证状态
echo "检查 GitHub 认证状态..."
gh auth status
if [ $? -ne 0 ]; then
    echo "您尚未登录 GitHub，请先登录："
    echo "运行命令: gh auth login"
    echo ""
    echo "选择:"
    echo "  - HTTPS"
    echo "  - GitHub.com"
    echo "  - Login with a web browser"
    echo "  - 在浏览器中完成身份验证"
    exit 1
fi

echo "✓ GitHub 认证成功！"

# 询问用户名和仓库名
read -p "请输入您的 GitHub 用户名: " GITHUB_USER
read -p "请输入仓库名 (默认: autohelper): " REPO_NAME
REPO_NAME=${REPO_NAME:-autohelper}

# 检查仓库是否已存在
if gh repo view "$GITHUB_USER/$REPO_NAME" &> /dev/null; then
    echo "⚠️ 仓库 $GITHUB_USER/$REPO_NAME 已存在！"
    read -p "是否继续使用现有仓库? (y/N): " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        echo "操作已取消"
        exit 1
    fi
else
    # 创建新仓库
    echo "创建仓库 $GITHUB_USER/$REPO_NAME ..."
    gh repo create "$GITHUB_USER/$REPO_NAME" --public --description "AutoHelper - 智能自动化助手工具箱"
    
    if [ $? -ne 0 ]; then
        echo "创建仓库失败，请检查仓库名是否已被使用"
        exit 1
    fi
    
    echo "✓ 仓库创建成功！"
fi

# 初始化并推送代码
echo "初始化本地仓库并推送代码..."

# 初始化 git
git init
git add .
git commit -m "Initial commit: AutoHelper v0.1.0"

# 设置远程仓库
git remote add origin "https://github.com/$GITHUB_USER/$REPO_NAME.git"
git branch -M main

# 推送代码
git push -u origin main

if [ $? -eq 0 ]; then
    echo "✓ 代码推送成功！"
    
    # 创建标签
    echo "创建版本标签..."
    git tag -a v0.1.0 -m "AutoHelper v0.1.0"
    git push origin v0.1.0
    
    echo "✓ 版本标签创建成功！"
    echo ""
    echo "🎉 AutoHelper 项目已成功发布到 GitHub！"
    echo "访问地址: https://github.com/$GITHUB_USER/$REPO_NAME"
    echo ""
    echo "接下来您可以："
    echo "1. 在 GitHub 上更新 README"
    echo "2. 添加 Issues 和 Projects 功能"
    echo "3. 设置 GitHub Pages（如果需要）"
    echo "4. 在社区分享您的项目"
else
    echo "✗ 推送代码失败，请检查错误信息"
    exit 1
fi