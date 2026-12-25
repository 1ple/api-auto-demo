# jsonplaceholder API 自动化测试

针对 [jsonplaceholder](https://jsonplaceholder.typicode.com) 的接口自动化测试项目，
使用 pytest + requests，覆盖正常路径、参数化数据驱动和异常/边界路径。

## 目录结构

    api-auto-demo/
    ├── conftest.py          # ApiClient 封装 + session 级 api_session fixture
    ├── pytest.ini           # 测试路径、HTML 报告配置
    ├── requirements.txt
    ├── data/
    │   └── posts.yaml       # 参数化数据（id + 期望状态码）
    ├── scripts/
    │   └── probe.py         # 手动探查接口响应的辅助脚本（非测试）
    └── tests/
        ├── test_posts.py        # 正常路径 + 参数化
        └── test_posts_error.py  # 异常路径 + 边界

## 安装

    python -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt

## 运行

    pytest

每次运行会在 `reports/report.html` 生成单文件 HTML 报告，可直接用浏览器打开。

## 设计取舍

- **session 级 fixture，而不是每条用例新建 Session**：`api_session` 在整个
  pytest 运行期间只创建一次 `requests.Session`，复用连接池；4 条用例耗时从
  13.7s 降到 2.2s。登录态、base_url、超时只在 `conftest.py` 定义一次。
- **数据与代码分离**：参数化用例从 `data/posts.yaml` 读 id 和期望状态码，
  加一条数据只改 YAML，不改测试逻辑。
- **异常用例单独成文件**：`test_posts_error.py` 与正常路径分离，失败信号
  不被正常用例稀释；每条异常用例断言至少包含状态码 + 一个业务/行为断言，
  不只断言状态码。
- **断言依据是接口的实际契约**：jsonplaceholder 的 POST 不校验必填字段，
  空 body 返回 201；异常用例按实际行为断言，并在注释中标注“生产环境通常
  应返回 400/422”，明确 mock 与真实系统的差异。
  
  ![pytest](https://github.com/1ple/api-auto-demo/actions/workflows/pytest.yml/badge.svg)