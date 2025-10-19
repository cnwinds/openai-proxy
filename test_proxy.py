import openai
import os
import time

# 配置OpenAI客户端指向我们的代理
client = openai.OpenAI(
    base_url="http://localhost:6000",  # 代理地址
    api_key="your-test-key"  # 这个密钥会被代理替换为.env中配置的实际密钥
)

def test_chat_completion():
    """测试聊天补全功能"""
    print("测试聊天补全...")
    
    try:
        response = client.chat.completions.create(
            model="claude-sonnet-4-20250514",
            messages=[
                {"role": "system", "content": "你是一个 helpful assistant."},
                {"role": "user", "content": "你好，这是测试消息！"}
            ],
            max_tokens=50
        )
        
        print("响应:")
        print(response.choices[0].message.content)
        print()
        
    except Exception as e:
        print(f"错误: {e}")
        print()

def test_models():
    """测试获取模型列表"""
    print("测试获取模型列表...")
    
    try:
        models = client.models.list()
        print("可用模型:")
        for model in models.data:
            print(f"- {model.id}")
        print()
        
    except Exception as e:
        print(f"错误: {e}")
        print()

if __name__ == "__main__":
    print("OpenAI Proxy 测试")
    print("=" * 30)
    
    # 等待代理启动
    time.sleep(2)
    
    # 测试功能
    test_models()
    test_chat_completion()
    
    print("测试完成!")