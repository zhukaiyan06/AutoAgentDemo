# 项目说明

本目录包含两个示例程序：
- `Team.py`：基于 AutoGen 的多智能体协作示例（产品经理/工程师/代码审查员/用户代理）。
- `bit_tracker.py`：使用 Streamlit 显示 BTC 实时价格的简单 Web 应用。

## 目录结构
- `Team.py` 多智能体协作主程序
- `bit_tracker.py` BTC 价格追踪应用
- `.env` 模型与 API 配置（需自行填写）
- `requirements.txt` 依赖列表（当前为空）

## 环境要求
- Python 3.10+（推荐 3.11）

## 安装依赖
若 `requirements.txt` 已填写依赖，可执行：
```bash
pip install -r requirements.txt
```

## 配置环境变量
在 `.env` 中配置模型信息（示例）：
```
LLM_API_KEY="你的key"
LLM_BASE_URL="你的base_url"
LLM_MODEL_ID="你的模型名"
```

## 运行方式

### 1) 多智能体协作
```bash
python Team.py
```

说明：
- `UserProxyAgent` 会等待用户输入；若需要全自动运行，可在 `Team.py` 中提供自动 `input_func`。
- 非 OpenAI 模型需提供 `model_info`（已在 `Team.py` 中处理）， 本文件的API为glm-4.7。
- 可以更换task创造你想要的项目，feel free to create!

### 2) BTC 价格追踪应用
```bash
streamlit run bit_tracker.py
```

说明：
- 该应用为Team.py多智能体协作的结果，你也可以更改task的输入，让这个智能体为你创建你想要的任务。
- 应用通过 Binance 公共 API 获取 BTC/USDT 实时行情。
- 若页面空白，请确认使用 `streamlit run` 启动。

## 常见问题
- **模型配置错误**：检查 `.env` 中 `LLM_*` 配置是否正确。
- **页面空白**：确认用 `streamlit run bit_tracker.py` 启动，或查看终端是否有异常信息。
- **无法获取行情**：可能是网络或 Binance API 访问限制。
