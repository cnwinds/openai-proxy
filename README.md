# OpenAI Proxy

一个兼容OpenAI协议的代理服务器，用于记录所有请求和响应的内容。该代理可以与Claude、GPT等AI服务配合使用，支持请求日志记录和监控。

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.68+-green.svg)](https://fastapi.tiangolo.com/)

## 功能

- 完全兼容OpenAI API协议
- 记录所有请求和响应的详细信息
- 支持环境变量配置
- 易于部署和使用
- 支持Claude等其他AI服务

## 快速开始

### 安装

1. 克隆项目:
   ```bash
   git clone https://github.com/cnwinds/openai-proxy.git
   cd openai-proxy
   ```

2. 安装依赖:
   ```bash
   pip install -r requirements.txt
   ```

3. 配置环境变量:
   ```bash
   cp env.example .env
   ```
   
   然后编辑 `.env` 文件，设置你的API密钥和其他配置:
   ```env
   OPENAI_BASE_URL=https://api.openai.com/v1
   OPENAI_API_KEY=your-api-key-here
   PROXY_HOST=0.0.0.0
   PROXY_PORT=6000
   ```

### 使用

启动代理服务器:
```bash
python main.py
```

默认情况下，代理将在 `http://0.0.0.0:6000` 上运行。

### Docker 部署

你也可以使用 Docker 来部署：

```bash
# 构建镜像
docker build -t openai-proxy .

# 运行容器
docker run -d \
  --name openai-proxy \
  -p 6000:6000 \
  -e OPENAI_BASE_URL=https://api.openai.com/v1 \
  -e OPENAI_API_KEY=your-api-key-here \
  openai-proxy
```

## 测试

项目包含一个测试脚本 `test_proxy.py`，可以用来验证代理是否正常工作：

```bash
python test_proxy.py
```

### 使用示例

还有一个简单的使用示例 `example.py`：

```bash
python example.py
```

**注意：在运行测试之前，请确保代理服务器正在运行。**

## 使用Claude模型

该代理支持Claude等其他AI服务。默认测试脚本已配置使用 `claude-sonnet-4-20250514` 模型。

确保在 `.env` 文件中配置了正确的Claude API端点和密钥：
```
OPENAI_BASE_URL=https://dashscope.aliyuncs.com/api/v2/apps/claude-code-proxy
OPENAI_API_KEY=your-claude-api-key
```

## 使用代理

将你的OpenAI API请求指向代理服务器地址，而不是直接指向OpenAI API。

例如，如果你的代理运行在 `http://localhost:6000`，那么你应该将API端点从:
```
https://api.openai.com/v1/chat/completions
```

改为:
```
http://localhost:6000/chat/completions
```

## 日志

所有请求和响应都会被记录到 `logs/proxy.log` 文件中，同时也会输出到控制台。

日志包含以下信息:
- 请求ID
- 时间戳
- HTTP方法
- URL
- 请求头和请求体
- 响应状态码
- 响应头

### 日志查看器

项目包含一个日志查看器工具 `log_viewer.py`，可以用来分析和查看日志：

```
python log_viewer.py
```

该工具可以：
- 显示日志摘要统计
- 查看请求-响应对
- 按不同条件过滤日志

## 配置

可以通过环境变量或 `.env` 文件配置以下参数:

| 环境变量 | 默认值 | 描述 |
|---------|--------|------|
| OPENAI_BASE_URL | https://api.openai.com/v1 | 目标AI服务的基础URL (例如Claude: https://dashscope.aliyuncs.com/api/v2/apps/claude-code-proxy) |
| OPENAI_API_KEY | (empty) | 目标AI服务的API密钥 |
| PROXY_HOST | 0.0.0.0 | 代理服务器监听的主机地址 |
| PROXY_PORT | 6000 | 代理服务器监听的端口 |

## 注意事项

1. 确保你的API密钥正确配置
2. 日志文件可能会变得很大，请定期清理
3. 不要在生产环境中将日志级别设置为DEBUG，以免记录敏感信息
4. 建议在生产环境中使用HTTPS

## 贡献

欢迎提交 Issue 和 Pull Request！

## 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。