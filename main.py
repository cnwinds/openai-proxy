import os
import json
import uuid
from datetime import datetime
from typing import Dict
import logging

from fastapi import FastAPI, Request, Response
from fastapi.responses import JSONResponse
import httpx
import uvicorn
from dotenv import load_dotenv

from logger import proxy_logger

# 加载环境变量
load_dotenv()

# 创建FastAPI应用
app = FastAPI(title="OpenAI Proxy", description="兼容OpenAI协议的代理，用于记录上下行内容")

# OpenAI API配置
OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
PROXY_HOST = os.getenv("PROXY_HOST", "0.0.0.0")
PROXY_PORT = int(os.getenv("PROXY_PORT", 6000))

# HTTP客户端
http_client = httpx.AsyncClient(
    timeout=httpx.Timeout(30.0),
    follow_redirects=True
)

@app.middleware("http")
async def log_requests_responses(request: Request, call_next):
    """记录请求和响应的中间件"""
    # 生成唯一请求ID
    request_id = str(uuid.uuid4())
    
    # 记录请求信息
    request_body = await request.body()
    proxy_logger.log_request(
        request_id=request_id,
        method=request.method,
        url=str(request.url),
        headers=dict(request.headers),
        body=request_body.decode() if request_body else None
    )
    
    # 调用下一个处理函数
    try:
        response = await call_next(request)
        
        # 记录响应信息
        response_body = b""
        if hasattr(response, "body"):
            response_body = response.body
        
        proxy_logger.log_response(
            request_id=request_id,
            status_code=response.status_code,
            headers=dict(response.headers),
            body=response_body.decode() if response_body else None
        )
        
        return response
    except Exception as e:
        # 记录错误信息
        proxy_logger.log_error(request_id, str(e))
        raise

@app.api_route("/{path:path}", methods=["GET", "POST", "PUT", "DELETE", "PATCH"])
async def proxy(request: Request, path: str):
    """代理所有请求到OpenAI API"""
    # 生成唯一请求ID
    request_id = str(uuid.uuid4())
    
    # 获取原始请求信息
    method = request.method
    headers = dict(request.headers)
    body = await request.body()
    
    # 记录请求信息
    proxy_logger.log_request(
        request_id=request_id,
        method=method,
        url=f"{OPENAI_BASE_URL}/{path}",
        headers=headers,
        body=body.decode() if body else None
    )
    
    # 移除与代理相关的头部，避免冲突
    headers_to_remove = ["host", "connection"]
    for header in headers_to_remove:
        headers.pop(header, None)
    
    # 添加OpenAI API密钥
    if OPENAI_API_KEY:
        headers["Authorization"] = f"Bearer {OPENAI_API_KEY}"
    
    # 构建目标URL
    target_url = f"{OPENAI_BASE_URL}/{path}"
    
    try:
        # 转发请求到OpenAI API
        proxy_response = await http_client.request(
            method=method,
            url=target_url,
            headers=headers,
            content=body,
            params=request.query_params
        )
        
        # 记录响应信息
        proxy_logger.log_response(
            request_id=request_id,
            status_code=proxy_response.status_code,
            headers=dict(proxy_response.headers),
            body=proxy_response.text
        )
        
        # 返回响应
        return Response(
            content=proxy_response.content,
            status_code=proxy_response.status_code,
            headers=dict(proxy_response.headers)
        )
    except Exception as e:
        # 记录错误信息
        proxy_logger.log_error(request_id, str(e))
        
        proxy_logger.logger.error(f"代理请求失败: {str(e)}")
        return JSONResponse(
            status_code=500,
            content={"error": {"message": f"代理请求失败: {str(e)}"}}
        )

@app.get("/health")
async def health_check():
    """健康检查端点"""
    return {"status": "healthy", "message": "OpenAI Proxy is running"}

@app.on_event("shutdown")
async def shutdown_event():
    """应用关闭时清理资源"""
    await http_client.aclose()

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host=PROXY_HOST,
        port=PROXY_PORT,
        reload=True
    )