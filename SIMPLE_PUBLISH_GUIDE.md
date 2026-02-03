# AutoHelper 简易发布指南

## 准备工作

1. **登录 GitHub CLI**（如果尚未登录）
   如果直接运行 `gh` 命令提示找不到，尝试使用完整路径：
   ```bash
   /opt/homebrew/bin/gh auth login
   ```
   
   或者在终端中运行：
   ```bash
   which gh
   ```
   如果找到了路径，使用完整路径运行命令，例如：
   ```bash
   /opt/homebrew/bin/gh auth login
   ```
   
   - 选择 HTTPS
   - 选择 GitHub.com
   - 选择 "Login with a web browser"
   - 在浏览器中完成身份验证

2. **验证登录**
   ```bash
   /opt/homebrew/bin/gh auth status
   ```

## 发布步骤

### 方法 1: 使用修复和发布脚本（推荐）

如果上述方法不起作用，我们提供了一个修复环境并发布项目的脚本：

1. **进入项目目录**
   ```bash
   cd /Users/apple/Desktop/clawdbot/projects/autohelper
   ```

2. **运行修复和发布脚本**
   ```bash
   ./fix_and_publish.sh
   ```

3. **按提示操作**

### 方法 2: 使用原始发布脚本

1. **进入项目目录**
   ```bash
   cd /Users/apple/Desktop/clawdbot/projects/autohelper
   ```

2. **运行发布脚本**
   ```bash
   ./publish.sh
   ```

3. **按提示输入您的 GitHub 用户名**

### 方法 3: 手动发布

1. **进入项目目录**
   ```bash
   cd /Users/apple/Desktop/clawdbot/projects/autohelper
   ```

2. **创建 GitHub 仓库**
   ```bash
   /opt/homebrew/bin/gh repo create autohelper --public --description "AutoHelper - 智能自动化助手工具箱"
   ```

3. **初始化本地仓库并推送**
   ```bash
   git init
   git add .
   git commit -m "Initial commit: AutoHelper v0.1.0"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/autohelper.git
   git push -u origin main
   ```

4. **创建版本标签**
   ```bash
   git tag -a v0.1.0 -m "AutoHelper v0.1.0"
   git push origin v0.1.0
   ```

## 验证发布

发布完成后，访问 https://github.com/YOUR_USERNAME/autohelper 确认项目已成功发布。

## 注意事项

- 请将 `YOUR_USERNAME` 替换为您的实际 GitHub 用户名
- 如果仓库名 `autohelper` 已被使用，请选择其他名称
- 确保您的 GitHub 账户具有创建公共仓库的权限
- 如果遇到 "command not found" 错误，尝试使用完整路径：`/opt/homebrew/bin/gh`
- 如果常规方法不起作用，请使用 `fix_and_publish.sh` 脚本