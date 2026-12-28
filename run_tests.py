"""PyCharm 离线测试入口，不访问真实模型或中间件。"""
import pytest


if __name__ == "__main__":
    raise SystemExit(pytest.main(["-q", "tests"]))
