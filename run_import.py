"""PyCharm/命令行启动知识导入服务：127.0.0.1:8000。"""
import uvicorn


if __name__ == "__main__":
    uvicorn.run("api.import_service:app", host="127.0.0.1", port=8000, reload=False)
