import warnings
warnings.filterwarnings("ignore")  # 关掉烦人的环境警告
from langchain.agents import create_agent
from  model.factory import chat_model
from utils.prompt_loader import load_system_prompt
from agent.tools.agent_tool import (get_summarize, get_weather, get_id, get_month,
                                    fill_context_for_report, get_city_name, get_external_data,
                                    )
from agent.tools.middleware import monitor_tool, log_before_model, report_prompt_switch
class ReactAgent:
    def __init__(self):
        self.agent = create_agent(
            model=chat_model,
            tools=[get_summarize, get_weather, get_id, get_month, fill_context_for_report, get_city_name, get_external_data],
            system_prompt=load_system_prompt(),
            middleware=[monitor_tool, log_before_model, report_prompt_switch],
        )


    def execute_stream(self, query):
        input_dict = {
            "messages": [
                {"role": "user", "content": query}
            ]
        }

        res = self.agent.stream(input_dict, stream_mode="values", context={"report": False})
        for chunk in res:
            if "messages" not in chunk:
                continue
            last_msg = chunk['messages'][-1]
            content = last_msg.content.strip() if hasattr(last_msg, 'content') else ""

            if content:
                yield content + '\n'

if __name__ == '__main__':
    agent = ReactAgent()
    res = agent.execute_stream("扫地机器人如何清洗")
    for chunk in res:
        print(chunk, end='', flush=True)


