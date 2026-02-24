from flask import Flask, render_template_string

# 初始化Flask应用
app = Flask(__name__)

# 模拟电机数据（实际使用时可替换为真实传感器数据）
motor_data = [
    {"id": 1, "name": "主输送电机", "status": "运行中", "speed": 1500, "temperature": 45, "voltage": 380},
    {"id": 2, "name": "搅拌电机", "status": "待机", "speed": 0, "temperature": 28, "voltage": 0},
    {"id": 3, "name": "冷却电机", "status": "故障", "speed": 0, "temperature": 68, "voltage": 380, "fault": "温度过高"}
]

# 定义首页路由，显示电机监控界面
@app.route('/')
def motor_dashboard():
    # 嵌入HTML/CSS，打造专业监控界面
    html_template = """
    <!DOCTYPE html>
    <html lang="zh-CN">
    <head>
        <meta charset="UTF-8">
        <title>海南海橡电机管理系统</title>
        <style>
            /* 整体样式 */
            body {
                font-family: Arial, sans-serif;
                margin: 20px;
                background-color: #f5f5f5;
            }
            .header {
                background-color: #2c3e50;
                color: white;
                padding: 15px;
                text-align: center;
                border-radius: 8px;
                margin-bottom: 20px;
            }
            /* 电机卡片样式 */
            .motor-card {
                background-color: white;
                border-radius: 8px;
                padding: 20px;
                margin: 10px 0;
                box-shadow: 0 2px 5px #ddd;
            }
            .motor-card h3 {
                margin-top: 0;
                color: #34495e;
            }
            /* 状态标签样式 */
            .status-running { color: green; font-weight: bold; }
            .status-standby { color: orange; font-weight: bold; }
            .status-fault { color: red; font-weight: bold; }
            /* 按钮样式 */
            .btn {
                padding: 8px 15px;
                border: none;
                border-radius: 4px;
                cursor: pointer;
                margin-right: 10px;
            }
            .btn-start { background-color: green; color: white; }
            .btn-stop { background-color: red; color: white; }
            .btn-reset { background-color: blue; color: white; }
        </style>
    </head>
    <body>
        <div class="header">
            <h1>电机实时监控系统</h1>
            <p>实时显示电机运行参数 | 状态告警 | 简易操作</p>
        </div>
        
        {% for motor in motors %}
        <div class="motor-card">
            <h3>电机{{ motor.id }}：{{ motor.name }}</h3>
            <p>状态：<span class="status-{{ motor.status.lower().replace(' ','') }}">{{ motor.status }}</span></p>
            <p>转速：{{ motor.speed }} r/min</p>
            <p>温度：{{ motor.temperature }} ℃</p>
            <p>电压：{{ motor.voltage }} V</p>
            {% if motor.fault %}
            <p>故障信息：<span class="status-fault">{{ motor.fault }}</span></p>
            {% endif %}
            <div>
                <button class="btn btn-start">启动</button>
                <button class="btn btn-stop">停止</button>
                <button class="btn btn-reset">复位故障</button>
            </div>
        </div>
        {% endfor %}
    </body>
    </html>
    """
    # 把电机数据传入模板
    return render_template_string(html_template, motors=motor_data)

# 启动应用
if __name__ == '__main__':
    app.run(debug=True)
