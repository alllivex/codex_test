# Codex Python Tutorial Web

一个科技感网页阅读项目，内容是“使用 Codex 进行 Python 前后端项目开发”的体系化教程。

## 环境

- Python 3.12+
- 当前推荐解释器：`E:\PythonEnvs\py312\python.exe`

## 启动

```powershell
E:\PythonEnvs\py312\python.exe src\codex_python_tutorial\server.py
```

然后打开：

```text
http://127.0.0.1:8000
```

## 项目结构

```text
src/codex_python_tutorial/
  server.py        # 标准库 HTTP 服务
web/
  index.html       # 教程页面
  static/
    styles.css     # 科技风样式
    app.js         # 导航、进度、交互
tests/
  test_project.py  # 基础结构测试
```

## 验证

```powershell
$env:PYTHONPATH="src"
E:\PythonEnvs\py312\python.exe -m unittest discover -s tests
```
