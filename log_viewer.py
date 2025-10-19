import json
import os
from datetime import datetime
from typing import List, Dict, Optional

class LogViewer:
    """日志查看器"""
    
    def __init__(self, log_file: str = "logs/proxy.log"):
        self.log_file = log_file
    
    def read_logs(self) -> List[Dict]:
        """读取所有日志条目"""
        logs = []
        if not os.path.exists(self.log_file):
            return logs
            
        with open(self.log_file, 'r', encoding='utf-8') as f:
            for line in f:
                try:
                    # 解析日志行
                    parts = line.strip().split(' - ', 3)
                    if len(parts) == 4:
                        timestamp_str, logger_name, level, message = parts
                        
                        # 提取JSON部分
                        json_start = message.find('{')
                        if json_start != -1:
                            json_str = message[json_start:]
                            log_entry = json.loads(json_str)
                            log_entry['log_timestamp'] = timestamp_str
                            log_entry['log_level'] = level
                            logs.append(log_entry)
                except Exception as e:
                    # 跳过解析失败的行
                    continue
                    
        return logs
    
    def filter_logs(self, logs: List[Dict], request_id: Optional[str] = None, 
                   log_type: Optional[str] = None, keyword: Optional[str] = None) -> List[Dict]:
        """过滤日志"""
        filtered_logs = logs
        
        if request_id:
            filtered_logs = [log for log in filtered_logs if log.get('request_id') == request_id]
            
        if log_type:
            filtered_logs = [log for log in filtered_logs if log.get('type') == log_type]
            
        if keyword:
            filtered_logs = [log for log in filtered_logs if keyword.lower() in json.dumps(log).lower()]
            
        return filtered_logs
    
    def get_request_response_pairs(self, logs: List[Dict]) -> Dict[str, Dict]:
        """获取请求-响应对"""
        pairs = {}
        
        for log in logs:
            request_id = log.get('request_id')
            if not request_id:
                continue
                
            if request_id not in pairs:
                pairs[request_id] = {}
                
            log_type = log.get('type')
            if log_type == 'request':
                pairs[request_id]['request'] = log
            elif log_type == 'response':
                pairs[request_id]['response'] = log
            elif log_type == 'error':
                pairs[request_id]['error'] = log
                
        return pairs
    
    def print_log_summary(self, logs: List[Dict]):
        """打印日志摘要"""
        total_logs = len(logs)
        request_count = len([log for log in logs if log.get('type') == 'request'])
        response_count = len([log for log in logs if log.get('type') == 'response'])
        error_count = len([log for log in logs if log.get('type') == 'error'])
        
        print(f"日志摘要:")
        print(f"  总日志数: {total_logs}")
        print(f"  请求日志数: {request_count}")
        print(f"  响应日志数: {response_count}")
        print(f"  错误日志数: {error_count}")
    
    def print_request_response_pair(self, pair: Dict):
        """打印请求-响应对"""
        request_id = pair.get('request', {}).get('request_id', 'N/A')
        print(f"\n请求ID: {request_id}")
        print("=" * 50)
        
        # 打印请求
        request = pair.get('request', {})
        if request:
            print(f"请求时间: {request.get('timestamp', 'N/A')}")
            print(f"方法: {request.get('method', 'N/A')}")
            print(f"URL: {request.get('url', 'N/A')}")
            print(f"请求体: {request.get('body', 'N/A')}")
        
        # 打印响应
        response = pair.get('response', {})
        if response:
            print(f"\n响应时间: {response.get('timestamp', 'N/A')}")
            print(f"状态码: {response.get('status_code', 'N/A')}")
            print(f"响应体: {response.get('body', 'N/A')}")
        
        # 打印错误
        error = pair.get('error', {})
        if error:
            print(f"\n错误时间: {error.get('timestamp', 'N/A')}")
            print(f"错误信息: {error.get('message', 'N/A')}")

def main():
    """主函数"""
    viewer = LogViewer()
    
    # 读取日志
    logs = viewer.read_logs()
    
    if not logs:
        print("没有找到日志文件或日志文件为空")
        return
    
    # 打印摘要
    viewer.print_log_summary(logs)
    
    # 获取请求-响应对
    pairs = viewer.get_request_response_pairs(logs)
    
    # 打印最近的几个请求-响应对
    print(f"\n最近的请求-响应对 (最多显示5个):")
    print("-" * 50)
    
    sorted_pairs = sorted(pairs.items(), 
                         key=lambda x: x[1].get('request', {}).get('timestamp', ''), 
                         reverse=True)
    
    for i, (request_id, pair) in enumerate(sorted_pairs[:5]):
        viewer.print_request_response_pair(pair)

if __name__ == "__main__":
    main()