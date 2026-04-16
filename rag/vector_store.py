import os
from langchain_chroma import Chroma
from langchain_core.documents import Document
from model.factory import embedding_model
from langchain_text_splitters import  RecursiveCharacterTextSplitter
from utils.config_handler import chroma_conf
from utils.path_tool import get_abs_path
from utils.file_handler import get_file_md5_hex, pdf_loader, txt_loader, listdir_with_allowed_type
from utils.logger_handler import logger

class VectorStoreService:
    def __init__(self):
        self.vector_store = Chroma(
            collection_name=chroma_conf['collection_name'],
            persist_directory=chroma_conf['persist_directory'],
            embedding_function=embedding_model
        )
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chroma_conf['chunk_size'],
            chunk_overlap=chroma_conf['chunk_overlap'],
            separators=chroma_conf['separators'],
            length_function=len
        )

    def get_retriever(self):
        return self.vector_store.as_retriever(search_kwargs={"k": chroma_conf['k']})

    def load_documents(self):
        def check_md5(md5_for_check):
            if not os.path.exists(get_abs_path(chroma_conf['md5_path'])):
                open(get_abs_path(chroma_conf['md5_path']), 'w', encoding='utf-8').close()
                return False
            with open(get_abs_path(chroma_conf['md5_path']), 'r', encoding='utf-8') as f:
                for line in f.readlines():
                    if line.strip() == md5_for_check:
                        return True
                return  False

        def save_md5(md5_str: str):
            with open(get_abs_path(chroma_conf['md5_path']), 'a', encoding='utf-8') as f:
                f.write(md5_str + '\n')

        def get_file_docs(read_path: str):
            if read_path.endswith('.pdf'):
                return pdf_loader(read_path)
            if read_path.endswith('.txt'):
                return txt_loader(read_path)
            return []

        allowed_files_path: list[str] = listdir_with_allowed_type(
            chroma_conf['data_path'],
            tuple(chroma_conf['allow_knowledge_file_type'])
        )
        print('allowed_files_path',len(allowed_files_path))
        for path in allowed_files_path:
            md5_hex = get_file_md5_hex(path)
            if check_md5(md5_hex):
                logger.info(f"[加载知识库]{path} has been loaded")
                continue
            try:
                documents: list[Document] = get_file_docs(path)

                if not documents:
                    logger.warning(f"[加载知识库]{path} is empty")
                    continue
                split_docs: list[Document]= self.text_splitter.split_documents(documents)
                if not split_docs:
                    logger.warning(f"[加载知识库]split {path} is empty")
                    continue
                self.vector_store.add_documents(documents)
                save_md5(md5_hex)
                logger.info(f"[加载知识库]{path} load success")
            except Exception as e:
                logger.error(f"[加载知识库]{path} load error:{str(e)}", exc_info=True)
                continue

# if __name__ == '__main__':
#     vs =VectorStoreService ()
#     vs.load_documents()
#
#     retriever = vs.get_retriever()
#     res = retriever.invoke('迷路')
#     for i in res:
#         print(f'==={i.page_content}+++++')


