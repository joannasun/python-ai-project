import  os, hashlib
from utils.path_tool import get_project_root
from utils.logger_handler import logger
from langchain_core.documents import Document
from langchain_community.document_loaders import  PyPDFLoader, TextLoader

def get_file_md5_hex(file_path):
    if not os.path.exists(file_path):
        logger.error(f"[md5 计算文件]{file_path} not exists")
        return
    if not os.path.isfile(file_path):
        logger.error(f"[md5 获取文件]{file_path} 不是文件")
        return
    md5_obj = hashlib.md5()
    chunk_size= 4096
    try:
        with open(file_path, 'rb') as f:
            while chunk := f.read(chunk_size):
                md5_obj.update(chunk)
        return md5_obj.hexdigest()
    except Exception as e:
        logger.error(f"[md5 获取文件]{file_path} 错误:{e}")

# 返回文件夹允许的文件列表
def listdir_with_allowed_type(file_path:str, allowed_types: tuple[str]):
    files =[]
    # 自动获取项目根目录 + data
    BASE_DIR = os.path.dirname(os.getcwd())  # 获取上一级目录（agent_project）
    path = os.path.join(BASE_DIR, file_path)

    print('path',path, allowed_types)

    if not os.path.isdir(path):
        logger.error(f"[md5 获取文件]{path} 不是文件夹")
        return allowed_types
    for file in os.listdir(path):
        if file.endswith(allowed_types):
            files.append(os.path.join(path, file))
    return tuple(files)

def pdf_loader(filepath:str, password:str = None)-> list[Document]:
    return PyPDFLoader(filepath, password).load()

def txt_loader(filepath:str)-> list[Document]:
    return TextLoader(filepath, encoding ='utf-8').load()