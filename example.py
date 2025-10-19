import openai
import time

def chat_with_proxy():
    """使用代理进行聊天"""
    # 配置客户端使用代理
    client = openai.OpenAI(
        base_url="http://localhost:6000",  # 代理地址
        api_key="your-api-key"  # 实际的API密钥会在代理中被替换
    )
    
    print("OpenAI Proxy 测试")
    print("=" * 30)
    
    try:
        # 发送聊天请求
        response = client.chat.completions.create(
            model="claude-sonnet-4-20250514",
            messages=[
                {"role": "system", "content": "你是一个 helpful assistant."},
                {"role": "user", "content": "请用中文回答：什么是人工智能？"}
            ],
            max_tokens=200
        )
        
        print("问题: 什么是人工智能？")
        print("回答:", response.choices[0].message.content)
        print()
        
        # 获取模型列表
        print("获取模型列表...")
        models = client.models.list()
        print("可用模型:")
        for model in models.data[:5]:  # 只显示前5个
            print(f"  - {model.id}")
        
    except Exception as e:
        print(f"错误: {e}")

if __name__ == "__main__":
    # 确保代理服务器正在运行
    print("请确保代理服务器正在运行 (python main.py)")
    input("按回车键继续...")
    
    chat_with_proxy()