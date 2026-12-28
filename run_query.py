"""PyCharm/命令行启动知识查询服务：127.0.0.1:8001。"""
import uvicorn


if __name__ == "__main__":
    uvicorn.run("api.query_service:app", host="127.0.0.1", port=8001, reload=False)
