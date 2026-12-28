"""离线测试禁止真实模型和中间件连接。"""
import os

os.environ["LOG_FILE_ENABLE"] = "False"
os.environ["LOG_CONSOLE_ENABLE"] = "False"
os.environ["WEB_SEARCH_ENABLED"] = "False"
