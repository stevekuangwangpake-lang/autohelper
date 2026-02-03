#!/bin/bash

# AutoHelper GitHub 发布脚本

echo "AutoHelper GitHub 发布脚本"
echo "==========================="

# 检查是否已安装必要的工具
echo "检查必要工具..."
if ! command -v git &> /dev/null; then
    echo "错误: 未找到 git，请先安装"
    exit 1
fi

if ! command -v gh &> /dev/null; then
    echo "错误: 未找到 gh (GitHub CLI)，请先安装"
    echo "macOS: brew install gh"
    echo "Ubuntu: sudo apt install gh"
    echo "Windows: winget install GitHub.cli"
    exit 1
fi

# 检查当前目录
echo "当前目录: $(pwd)"
echo "项目根目录: $PWD"

# 检查GitHub认证状态
echo "检查GitHub认证状态..."
gh auth status
if [ $? -ne 0 ]; then
    echo "您尚未登录GitHub，请先运行: gh auth login"
    echo "然后重试此脚本"
    exit 1
fi

echo "GitHub认证成功！"

# 询问用户名
read -p "请输入您的GitHub用户名: " GITHUB_USER

# 询问仓库名
read -p "请输入仓库名 (默认: autohelper): " REPO_NAME
REPO_NAME=${REPO_NAME:-autohelper}

# 创建仓库
echo "创建仓库 $GITHUB_USER/$REPO_NAME ..."
gh repo create "$GITHUB_USER/$REPO_NAME" --public --description "AutoHelper - 智能自动化助手工具箱"

if [ $? -ne 0 ]; then
    echo "创建仓库失败，请检查仓库名是否已被使用"
    exit 1
fi

echo "仓库创建成功！"

# 配置git
echo "配置git..."
git init
git add .
git commit -m "Initial commit: AutoHelper v0.1.0"

# 添加远程仓库
git remote add origin "https://github.com/$GITHUB_USER/$REPO_NAME.git"
git branch -M main

# 推送代码
echo "推送代码到GitHub..."
git push -u origin main

if [ $? -eq 0 ]; then
    echo "代码推送成功！"
    echo "您的项目现在可以在 https://github.com/$GITHUB_USER/$REPO_NAME 访问"
    
    # 创建标签
    echo "创建版本标签..."
    git tag -a v0.1.0 -m "AutoHelper v0.1.0"
    git push origin v0.1.0
    
    echo "版本标签创建成功！"
    echo ""
    echo "🎉 AutoHelper 项目已成功发布到 GitHub！"
    echo "访问地址: https://github.com/$GITHUB_USER/$REPO_NAME"
    echo ""
    echo "接下来您可以："
    echo "1. 在GitHub上创建README的首部更新"
    echo "2. 添加Issues和Projects功能"
    echo "3. 设置GitHub Pages（如果需要）"
    echo "4. 在社区分享您的项目"
else
    echo "推送代码失败，请检查错误信息"
    exit 1
fi