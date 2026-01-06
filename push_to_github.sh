#!/bin/bash

# 统计查询Agent项目推送脚本
# 使用方法: ./push_to_github.sh

echo "=== 统计查询Agent项目推送脚本 ==="
echo ""

# 检查是否在Git仓库中
if [ ! -d ".git" ]; then
    echo "错误: 当前目录不是Git仓库"
    echo "请在项目根目录运行此脚本"
    exit 1
fi

# 检查远程仓库
REMOTE_URL=$(git remote get-url origin 2>/dev/null)
if [ -z "$REMOTE_URL" ]; then
    echo "提示: 未配置远程仓库"
    echo "正在添加远程仓库..."
    git remote add origin https://github.com/MasterJackie/statisticBolt.git
    echo "远程仓库添加成功"
fi

# 显示当前状态
echo ""
echo "当前Git状态:"
git status

echo ""
echo "即将执行的命令:"
echo "1. git add ."
echo "2. git commit -m '更新: 统计查询Agent项目'"
echo "3. git push -u origin main"
echo ""

# 询问是否继续
read -p "是否继续? (y/n): " confirm
if [ "$confirm" != "y" ]; then
    echo "已取消操作"
    exit 0
fi

# 执行Git操作
echo ""
echo "正在添加文件..."
git add .

echo "正在创建提交..."
git commit -m "更新: 统计查询Agent项目"

echo ""
echo "正在推送到GitHub..."
echo "注意: 如果使用HTTPS推送，需要输入GitHub用户名和密码（或Personal Access Token）"
echo "如果推送失败，请参考 LOCAL_DEPLOYMENT.md 文档使用SSH方式推送"
echo ""

git push -u origin main

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ 推送成功！"
    echo "项目地址: https://github.com/MasterJackie/statisticBolt"
else
    echo ""
    echo "❌ 推送失败"
    echo "请检查错误信息或参考 LOCAL_DEPLOYMENT.md 文档"
fi
