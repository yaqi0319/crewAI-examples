import os
from crewai import Agent, Task, Crew, LLM

# 从环境变量读取大模型配置
custom_llm = LLM(
    model=os.getenv("COMPANY_MODEL_NAME", "DeepSeek-V3.1"),
    base_url=os.getenv("COMPANY_API_BASE"),
    api_key=os.getenv("COMPANY_API_KEY")
)

# 定义简单的问候Agent
greeter = Agent(
    role='友好问候者',
    goal='向用户发送友好的问候信息',
    backstory='你是一个热情友好的AI助手，专门负责发送温暖的问候。',
    llm=custom_llm,
    allow_delegation=False
)

# 定义简单的问候任务
greeting_task = Task(
    description='向用户发送一个简单友好的问候，包含当前日期。',
    agent=greeter,
    expected_output='一段友好的问候文字，包含当前日期。'
)

# 组建团队并运行
crew = Crew(
    agents=[greeter],
    tasks=[greeting_task],
    verbose=True
)

result = crew.kickoff()
print("\n" + "="*50)
print("HelloWorld CrewAI 示例结果:")
print("="*50)
print(result)
