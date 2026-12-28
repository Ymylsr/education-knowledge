# 教育知识库

面向课程介绍、课程文档、项目文档和题库的 RAG 项目。技术路线为 FastAPI + LangGraph + Milvus + MongoDB + MinIO + BGE-M3 + Reranker。

## 用 PyCharm 打开并运行

1. 在 PyCharm 选择 **File → Open**，直接打开本 `demo` 文件夹，不要只打开上级资料目录。
2. 首次打开时在项目目录执行 `uv sync --extra test`，uv 会按 `.python-version` 和 `uv.lock` 创建并同步项目内环境；本次已经执行完成。
3. 等待 PyCharm 加载 `.run` 中的共享配置。解释器使用项目内的 `.venv\Scripts\python.exe`。
4. 如果 PyCharm 没有自动识别解释器，进入 **Settings → Project → Python Interpreter → Add Interpreter → Existing**，选择 `.venv\Scripts\python.exe`。
5. 在右上角运行配置下拉框选择：
   - `01-导入服务`：仅启动导入服务，端口 8000。
   - `02-查询服务`：仅启动查询服务，端口 8001。
   - `03-启动全部-本地uv`：一次启动两个服务；停止该配置会同时停止两个子进程。
   - `04-离线测试`：运行全部离线测试，不调用真实模型或中间件。
6. 启动后访问：
   - 导入页面：`http://127.0.0.1:8000/import.html`
   - 聊天页面：`http://127.0.0.1:8001/chat.html`
   - 健康检查：`http://127.0.0.1:8000/health`、`http://127.0.0.1:8001/health`

启动服务不会自动导入资料。真实导入和检索前仍需准备中间件、模型配置并完成数据导入。也可以在项目根目录执行 `uv run python run_all.py` 启动全部服务。

如果 PyCharm 已打开且仍显示旧的解释器路径，先停止旧配置并重启 PyCharm，让它重新加载 `.run`，然后选择带“本地uv”后缀的新配置。运行配置已改为跟随项目 SDK，不再保存参考项目解释器路径。两个服务的根路径也会分别跳转到导入页和聊天页。

## 功能

- 仅接收 PDF、MD，其他格式返回文件类型不匹配。
- PDF 通过 MinerU 转 Markdown；图片经视觉模型总结并上传 MinIO。
- 课程、项目文档、课程文档、题目统一保留来源元数据。
- 普通混合向量检索、HyDE、MCP 联网搜索、RRF 融合、Reranker 精排。
- 课程与题库结构化查询，综合知识问答附来源引用。
- 题目 `detail` 查看完整答案，`practice` 默认隐藏答案，追问“查看答案”后揭示。
- MongoDB 多轮历史、SSE 流式输出、导入与聊天页面。

## 配置

1. 复制 `.env.example` 为 `.env`，按本机环境填写。
2. 数据库与集合使用本项目的独立名称，不与参考项目混用。
3. 未填写的共享模型配置可从 `REFERENCE_ENV_FILE` 读取，密钥不写入代码。
4. 准备 BGE-M3、BGE Reranker、Milvus、MongoDB、MinIO、MinerU 与 MCP 服务。

## 启动

项目支持 Python `>=3.12,<3.14`，当前 uv 环境使用 Python 3.13。于本目录执行：

```powershell
uv sync --extra test
uv run python run_import.py
# 或另开终端执行：uv run python run_query.py
# 一次启动两个服务：uv run python run_all.py
```

- 导入页面：`http://127.0.0.1:8000/import.html`
- 聊天页面：`http://127.0.0.1:8001/chat.html`
- 导入接口文档：`http://127.0.0.1:8000/docs`
- 查询接口文档：`http://127.0.0.1:8001/docs`

## 离线验证

```powershell
uv run python -m compileall -q api common models repositories processor services utils scripts tests
uv run --extra test python run_tests.py
```

离线测试不访问真实模型和中间件。真实服务联调、全量资料导入不在离线测试范围内。

本次自检结果：

- 全部 Python 文件编译检查通过。
- 18 项离线测试已在项目内 uv 环境中通过。
- 两个页面的内联 JavaScript 语法检查通过。
- 真实资料只读解析核对：219 个课程系列、657 门课程、73 个题库、1752 道题；课程编码无缺失，题目题干和答案无缺失。
- 尚未执行真实模型调用、数据库写入、服务联调和全量资料入库。

## 环境与目录导入

```powershell
uv run python -m scripts.check_environment
uv run python -m scripts.import_directory
```

`scripts/import_directory.py` 用于扫描确认过的资料目录并逐文件执行导入图。默认只扫描 PDF、MD，原始文件只读。

## 数据与追溯

MongoDB 保存课程、题目、任务和聊天历史；Milvus 保存语义切片。引用按 `content_type + source_id + section_id/question_code` 关联，未在资料中出现的课程与题库关系不会被补造。
