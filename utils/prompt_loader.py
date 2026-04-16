from utils.config_handler import prompt_conf, rag_conf, chroma_conf
from utils.path_tool import get_abs_path
from utils.logger_handler import logger

def load_system_prompt():
    try:
        prompt_path = get_abs_path(prompt_conf['main_prompt_path'])
    except KeyError as e:
        logger.error(f'load system prompt error:str{e}')
        raise e
    try:
        return open(prompt_path, 'r', encoding='utf-8').read()
    except Exception as e:
        logger.error(f'load system prompt parse error:{e}')
        raise e

def rag_system_prompt():
    try:
        prompt_path = get_abs_path(prompt_conf['rag_summarize_prompt_path'])
    except KeyError as e:
        logger.error(f'rag_summarize_prompt_path error:str{e}')
        raise e
    try:
        return open(prompt_path, 'r', encoding='utf-8').read()
    except Exception as e:
        logger.error(f'rag_summarize_prompt_path parse error:{e}')
        raise e

def report_system_prompt():
    try:
        prompt_path = get_abs_path(prompt_conf['report_prompt_path'])
    except KeyError as e:
        logger.error(f'report_prompt_path error:str{e}')
        raise e
    try:
        return open(prompt_path, 'r', encoding='utf-8').read()
    except Exception as e:
        logger.error(f'report_prompt_path parse error:{e}')
        raise e

if __name__ == '__main__':
    print(rag_system_prompt())
