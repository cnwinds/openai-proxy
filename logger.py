import os
import json
import logging
from datetime import datetime
from typing import Dict, Any

class ProxyLogger:
    """代理日志记录器"""
    
    def __init__(self, log_dir: str = "logs"):
        self.log_dir = log_dir
        self._ensure_log_dir()
        self._setup_logger()
    
    def _ensure_log_dir(self):
        """确保日志目录存在"""
        if not os.path.exists(self.log_dir):
            os.makedirs(self.log_dir)
    
    def _setup_logger(self):
        """设置日志记录器"""
        # 创建日志记录器
        self.logger = logging.getLogger("openai_proxy")
        self.logger.setLevel(logging.INFO)
        
        # 避免重复添加处理器
        if not self.logger.handlers:
            # 文件处理器
            log_file = os.path.join(self.log_dir, "proxy.log")
            file_handler = logging.FileHandler(log_file, encoding='utf-8')
            file_handler.setLevel(logging.INFO)
            
            # 控制台处理器
            console_handler = logging.StreamHandler()
            console_handler.setLevel(logging.INFO)
            
            # 创建格式器并添加到处理器
            formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
            )
            file_handler.setFormatter(formatter)
            console_handler.setFormatter(formatter)
            
            # 添加处理器到记录器
            self.logger.addHandler(file_handler)
            self.logger.addHandler(console_handler)
    
    def log_request(self, request_id: str, method: str, url: str, headers: Dict[str, str], body: str = None):
        """记录请求信息"""
        request_info = {
            "request_id": request_id,
            "timestamp": datetime.utcnow().isoformat(),
            "type": "request",
            "method": method,
            "url": url,
            "headers": headers,
            "body": body
        }
        
        self.logger.info(f"REQUEST [{request_id}]: {json.dumps(request_info, ensure_ascii=False)}")
    
    def log_response(self, request_id: str, status_code: int, headers: Dict[str, str], body: str = None):
        """记录响应信息"""
        response_info = {
            "request_id": request_id,
            "timestamp": datetime.utcnow().isoformat(),
            "type": "response",
            "status_code": status_code,
            "headers": headers,
            "body": body
        }
        
        self.logger.info(f"RESPONSE [{request_id}]: {json.dumps(response_info, ensure_ascii=False)}")
    
    def log_error(self, request_id: str, error_message: str):
        """记录错误信息"""
        error_info = {
            "request_id": request_id,
            "timestamp": datetime.utcnow().isoformat(),
            "type": "error",
            "message": error_message
        }
        
        self.logger.error(f"ERROR [{request_id}]: {json.dumps(error_info, ensure_ascii=False)}")

# 创建全局日志记录器实例
proxy_logger = ProxyLogger()