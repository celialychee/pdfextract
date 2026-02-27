import argparse
import json
import time
import requests
from typing import Iterator, Dict, Any, Optional

class Qwen3Client:
    """用于与运行Qwen3的vLLM服务通信的客户端，兼容OpenAI API格式"""
    def __init__(self, base_url: str = "http://localhost:54257"):
        """
        初始化客户端
        
        Args:
            base_url: vLLM服务的基础URL
        """
        self.base_url = base_url
        self.headers = {"Content-Type": "application/json"}
    
    def chat_completions(
        self,
        messages: list,
        model: str = "Qwen/Qwen3-0.6B",
        temperature: float = 0.7,
        top_p: float = 0.8,
        top_k: int = 20,
        max_tokens: int = 6000,
        presence_penalty: float = 1.5,
        frequency_penalty: float = 0.0,
        stream: bool = False,
        enable_thinking: bool = False,
        stop: Optional[list] = None,
        n: int = 1,
        best_of: int = 1,
        logprobs: Optional[int] = None,
        echo: bool = False,
        suffix: Optional[str] = None,
        logit_bias: Optional[Dict[str, float]] = None,
        user: Optional[str] = None
    ) -> Dict[str, Any] | Iterator[Dict[str, Any]]:
        """
        发送聊天完成请求，兼容OpenAI API格式
        
        Args:
            messages: 消息列表，格式为[{"role": "user", "content": "..."}, ...]
            model: 模型名称
            temperature: 温度参数，控制随机性 (0.0-2.0)
            top_p: Top-p采样参数，控制多样性
            top_k: Top-k采样参数，控制候选token数量
            max_tokens: 最大生成token数
            presence_penalty: 存在惩罚系数，抑制重复话题
            frequency_penalty: 频率惩罚系数，抑制重复词语
            stream: 是否使用流式响应
            enable_thinking: 是否启用思考过程
            stop: 停止生成的token列表
            n: 生成的回复数量
            best_of: 生成多个回复并选择最佳的
            logprobs: 返回的log概率数量
            echo: 是否回显输入
            suffix: 生成文本的后缀
            logit_bias: token概率偏置
            user: 用户标识
            
        Returns:
            如果stream为False，返回完整响应字典
            如果stream为True，返回响应生成器
        """
        endpoint = "/v1/chat/completions"
        url = f"{self.base_url}{endpoint}"
        
        payload = {
            "model": model,
            "messages": messages,
            "temperature": temperature,
            "top_p": top_p,
            "top_k": top_k,
            "max_tokens": max_tokens,
            "presence_penalty": presence_penalty,
            "frequency_penalty": frequency_penalty,
            "stream": stream,
            "chat_template_kwargs": {"enable_thinking": enable_thinking},
        }
        
        # 添加可选参数
        if stop is not None:
            payload["stop"] = stop
        if n != 1:
            payload["n"] = n
        if best_of != 1:
            payload["best_of"] = best_of
        if logprobs is not None:
            payload["logprobs"] = logprobs
        if echo:
            payload["echo"] = echo
        if suffix is not None:
            payload["suffix"] = suffix
        if logit_bias is not None:
            payload["logit_bias"] = logit_bias
        if user is not None:
            payload["user"] = user
        
        response = requests.post(url, headers=self.headers, json=payload)
        if response.status_code != 200:
            raise Exception(f"请求失败: {response.status_code}, {response.text}")
        if stream:
            return self._parse_stream_response(response)
        else:
            return response.json()
    
    def _parse_stream_response(self, response) -> Iterator[Dict[str, Any]]:
        """
        解析流式响应
        Args:
            response: 请求响应对象
        Yields:
            每次生成的文本块的字典
        """
        for line in response.iter_lines():
            if line:
                # 移除SSE前缀
                line = line.decode('utf-8')
                if line.startswith('data: '):
                    line = line[6:]
                
                # 处理特殊的结束标记
                if line == '[DONE]':
                    break
                    
                try:
                    chunk = json.loads(line)
                    yield chunk
                except json.JSONDecodeError as e:
                    print(f"解析流数据时出错: {e}, 数据: {line}")