🚆 铁路安全风险大数据分析与职工管理系统
本系统是一款专为铁路机务/电务段设计的安全风险管控终端。通过大数据分析技术，实现对铁路职工安全生产状态的实时监控、违章档案检索及风险动态画像。

✨ 核心功能
🔍 智能档案检索：支持通过工号、姓名快速调取职工全量安全档案。

📊 风险动态画像：基于 ECharts 实现多维数据可视化，涵盖违章类别占比、近90天风险趋势等。

🚨 安全预警看板：首页集成“月度违章统计”与“安全生产天数”核心指标，实时把控全局态势。

🖱️ 交互式 UI：采用深色科技感大屏设计，搜索框支持全局自由拖拽，适配多窗口作业环境。

🔐 权限管理：集成 Django 内置认证系统，确保敏感安全档案仅限授权人员查阅。

🛠️ 技术栈
后端: Python / Django (核心逻辑与数据库管理)

前端: Bootstrap 5 / HTML5 / CSS3 (现代响应式布局)

可视化: ECharts 5.x (动态图表渲染)

部署: 支持 cpolar 内网穿透或 Streamlit 高速原型部署

🚀 快速启动
1. 环境准备
确保已安装 Python 3.8 或更高版本。

Bash

# 克隆仓库
git clone https://github.com/你的用户名/你的仓库名.git
cd railway-safety-system

# 安装依赖
pip install -r requirements.txt
2. 初始化数据库
Bash

python manage.py makemigrations
python manage.py migrate
3. 创建管理员账号
Bash

python manage.py createsuperuser
4. 启动服务
Bash

python manage.py runserver 0.0.0.0:8888
访问地址：http://127.0.0.1:8888/

📂 项目结构预览
Plaintext

├── core/               # Django 项目主配置
├── static/             # 静态资源 (CSS, JS, 科技感背景图)
├── templates/          # HTML 模板 (核心 search.html)
├── apps/               # 业务模块 (职工数据处理)
├── db.sqlite3          # 数据库文件 (开发环境)
└── manage.py           # 项目管理脚本
📸 界面预览
科技感看板：深蓝冷色调界面，符合铁路指挥中心审美。

数据画像：自动生成每位职工的安全信用评分曲线。

🤝 贡献与反馈
如果您在部署过程中遇到任何问题，或对铁路安全算法有改进建议，欢迎提交 Issue 或 Pull Request。
