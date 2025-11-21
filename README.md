# Fake API

一个模拟 OpenAI `/v1/chat/completions` 端点的 mock LLM API 服务器。该工具对于测试 LLM 集成、验证错误处理以及调试流式响应非常有用，且无需承担真实提供商的成本或延迟。

## 功能特性

-   **OpenAI 兼容**: 实现了 `/v1/chat/completions` 端点结构。
-   **流式支持**: 模拟逐个 token 的流式响应，并带有逼真的延迟。
-   **请求日志**: 自动将所有传入的请求负载保存为 JSON 文件到 `called/` 目录中以供检查。
-   **可配置**: 接受标准的 OpenAI 参数，如 `model`、`messages` 和 `stream`。

##先决条件

-   Python 3.12 或更高版本

## 安装

1.  克隆仓库：
    ```bash
    git clone <repository-url>
    cd fake_api
    ```

2.  安装依赖：
    ```bash
    pip install flask
    ```
    *注意：本项目需要 Flask 3.1.2 或更新版本。*

## 使用方法

1.  启动服务器：
    ```bash
    python main.py
    ```
    服务器将在 `http://0.0.0.0:5001` 上启动。

2.  向 API 发送请求。

### API 参考

**端点**: `POST /v1/chat/completions`

**参数**:

-   `model` (string): 使用的模型 ID (例如 "gpt-3.5-turbo")。
-   `messages` (array): 包含迄今为止对话的消息列表。
-   `stream` (boolean): 如果设置为 `true`，将发送部分消息增量。

### 示例

#### 非流式请求

```bash
curl http://localhost:5001/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-3.5-turbo",
    "messages": [{"role": "user", "content": "Hello!"}]
  }'
```

#### 流式请求

```bash
curl http://localhost:5001/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{
    "model": "gpt-3.5-turbo",
    "messages": [{"role": "user", "content": "Hello!"}],
    "stream": true
  }'
```

## 日志记录

服务器接收到的每个请求都会记录到 `called/` 目录中。日志文件名遵循 `YYYY-MM-DD HH:MM:SS_RANDOM.json` 格式，并包含请求的完整 JSON 主体。
