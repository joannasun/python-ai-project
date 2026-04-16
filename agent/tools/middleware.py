from typing import Callable
from langchain.agents import AgentState
from langchain.agents.middleware import wrap_tool_call, before_model, dynamic_prompt, ModelRequest
from langchain.tools.tool_node import ToolCallRequest
from langchain_core.messages import ToolMessage
from langgraph.types import Command
from langgraph.runtime import Runtime
from utils.logger_handler import logger
from utils.prompt_loader import load_system_prompt, rag_system_prompt, report_system_prompt

@wrap_tool_call
def monitor_tool(
        request: ToolCallRequest,
        handler: Callable[[ToolCallRequest], ToolMessage | Command]
)-> ToolMessage | Command:
    logger.info(f"[工具调用] {request.tool_call['name']} 参数 {request.tool_call['args']}")
    try:
        result = handler(request)
        logger.info(f"[工具调用] {request.tool_call['name']} success")
        if request.tool_call['name'] == 'fill_context_for_report':
            request.runtime.context['report'] =True
        return result
    except Exception as e:
        logger.error(f"[工具调用] {request.tool_call['name']} fail error:{str(e)}")
        raise e

@before_model
def log_before_model(
        state: AgentState,
        runtime: Runtime
):
    logger.info(f"[模型即将调用] {len(state['messages'])}条消息")
    # print(f"[模型即将调用] {state['messages']}")
    last_msg = state['messages'][-1]
    msg_type = last_msg.__class__.__name__  # 这才是正确写法！
    content = last_msg.content.strip() if hasattr(last_msg, 'content') else ""

    logger.debug(f"[模型即将调用] 消息类型: {msg_type} | 内容: {content}")
    # logger.debug(f"[模型即将调用] {type(state['messages'][-1].__name__)} | {state['messages'][-1].content}")
    # return None

@dynamic_prompt
def report_prompt_switch(
        request: ModelRequest,
):
    is_report = request.runtime.context.get('report', False)
    if is_report:
        return report_system_prompt()
    return load_system_prompt()
