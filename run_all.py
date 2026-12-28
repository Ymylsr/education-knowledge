"""在 PyCharm 中一次启动导入与查询服务；停止此配置会同时停止两个子进程。"""
import multiprocessing
import time

import uvicorn


def _serve(module: str, port: int) -> None:
    uvicorn.run(module, host="127.0.0.1", port=port, reload=False)


def main() -> None:
    processes = [
        multiprocessing.Process(target=_serve, args=("api.import_service:app", 8000), name="edu-import"),
        multiprocessing.Process(target=_serve, args=("api.query_service:app", 8001), name="edu-query"),
    ]
    failed = []
    try:
        for process in processes:
            process.start()
        while all(process.is_alive() for process in processes):
            time.sleep(0.5)
        failed = [f"{process.name}(exit={process.exitcode})" for process in processes if process.exitcode]
    except KeyboardInterrupt:
        print("正在停止教育知识库服务…")
    finally:
        for process in processes:
            if process.is_alive():
                process.terminate()
        for process in processes:
            process.join(timeout=5)
    if failed:
        raise RuntimeError("服务异常退出：" + "、".join(failed))


if __name__ == "__main__":
    multiprocessing.freeze_support()
    main()
