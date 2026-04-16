import time
from langchain_core.tools import  tool
from numpy import random

from utils.config_handler import agent_conf
from utils.path_tool import  get_abs_path
from rag.rag_service import RagService
import os
from utils.logger_handler import logger

rag = RagService ()
@tool(description="从向量存储中检索参考资料")
def get_summarize(query: str):
    return rag.rag_summarize(query)

@tool(description="获取指定城市天气并且用字符串返回")
def get_weather(city: str):
    return f"city{city}天气晴朗。 气温26"

@tool(description="获取用户所在城市名称")
def get_city_name()->str:
    return random.choice(["北京", "上海", "广州", "深圳", "杭州"])

@tool(description="获取ID")
def get_id()->str:
    return random.choice(["1001", "1002", "1003", "1004", "1005"])

@tool(description="获取当前月份")
def get_month()->str:
    return random.choice(["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12"])

external_data = {}
def genearte_external_data():
    if not external_data:
        external_data_path = get_abs_path(agent_conf['external_data_path'])
        if not os.path.exists(external_data_path):
            raise FileNotFoundError(f"[外部数据]文件不存在:{external_data_path}")
        with open(external_data_path, 'r', encoding='utf-8') as f:
            for line in f.readlines():

                arr: list[str] = line.strip().split(',')
                user_id: str = arr[0].replace('"',"")
                feature: str = arr[1].replace('"',"")
                efficiency: str = arr[2].replace('"',"")
                consumables: str = arr[3].replace('"',"")
                comparison: str = arr[4].replace('"',"")
                time: str = arr[5].replace('"',"")
                if user_id not in external_data:
                    external_data[user_id] = {}
                    external_data[user_id][time] = {
                        '特征': feature,
                        '效率': efficiency,
                        '焊材': consumables,
                        '对比': comparison,
                    }

@tool(description="获取外部数据《以纯字符串返回，无数据返回空字符串")
def get_external_data(user_id: str, month: str)->str:
    genearte_external_data()
    try:
        return external_data[user_id][ month]
    except KeyError:
        logger.error(f"[外部数据]获取数据失败:{user_id} {month}")
    return ""

@tool(description="无入参无返回值调用后触发")
def fill_context_for_report():
    return 'fill_context_for_report 已经调用'
if __name__  == '__main__':
    print(get_external_data('1010','2025-01'))