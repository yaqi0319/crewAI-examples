# HelloWorld CrewAI 示例

这是一个最简单的CrewAI示例，用于演示CrewAI的基本概念和工作流程。

## 示例特点

- **极简设计**: 只有1个Agent和1个Task
- **零外部依赖**: 不使用搜索工具或其他外部API
- **单文件结构**: 所有代码都在main.py中
- **快速验证**: 直接运行即可看到结果

## 文件结构

```
hello_world/
├── main.py          # 主程序文件
└── README.md        # 说明文档
```

## 环境配置

### 本地开发
1. 复制环境变量示例文件：
```bash
cp .env.example .env
```

2. 编辑 `.env` 文件，填入你的API配置：
```
COMPANY_API_BASE=https://your-api-base-url.com
COMPANY_API_KEY=your-api-key-here
COMPANY_MODEL_NAME=your-model-name
```

### GitHub Secrets（推荐）
在GitHub仓库的Settings → Secrets and variables → Actions中设置：
- `COMPANY_API_BASE`: API基础URL
- `COMPANY_API_KEY`: API密钥
- `COMPANY_MODEL_NAME`: 模型名称（可选）

## 运行方法

1. 安装依赖：
```bash
cd crews/hello_world
pip install -r requirements.txt
```

2. 运行示例：
```bash
python main.py
```

## 代码说明

### Agent定义
- **角色**: 友好问候者
- **目标**: 向用户发送友好的问候信息
- **背景**: 热情友好的AI助手，专门负责发送温暖的问候

### Task定义
- **描述**: 向用户发送一个简单友好的问候，包含当前日期
- **预期输出**: 一段友好的问候文字，包含当前日期

### Crew配置
- **Agents**: 1个问候Agent
- **Tasks**: 1个问候任务
- **流程**: 顺序执行

## 预期输出

运行后，你将看到类似以下的输出：
```
==================================================
HelloWorld CrewAI 示例结果:
==================================================
[问候Agent生成的友好问候文字]
```

## 学习价值

这个例子完美展示了CrewAI的核心概念：
- **Agent**: AI角色的定义和配置
- **Task**: 具体任务的描述和预期输出
- **Crew**: 将Agent和Task组合成工作流
- **协作**: Agent执行Task并产生结果

## 进阶建议

一旦理解了这个基本示例，你可以：
1. 添加更多Agent来创建更复杂的工作流
2. 为Agent添加工具（如搜索、文件操作等）
3. 创建更复杂的任务链
4. 集成外部API和服务
