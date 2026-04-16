''''
总结服务类 用户提问， 搜索参考资料， 让模型总结回复
'''
from langchain_core.output_parsers import StrOutputParser

from rag.vector_store import VectorStoreService
from utils.prompt_loader import rag_system_prompt
from langchain_core.prompts import PromptTemplate
from model.factory import chat_model

class RagService(object):
    def __init__(self):
        self.vector_store = VectorStoreService()
        self.vector_store.load_documents()
        self.retriever = self.vector_store.get_retriever()
        self.model = chat_model
        self.prompt_text = rag_system_prompt()
        self.prompt_template = PromptTemplate.from_template(self.prompt_text)
        self.chain = self._init_chain()

    def _init_chain(self):
        chain = self.prompt_template | self.model | StrOutputParser()
        return chain

    def retriever_docs(self, question):
        return self.retriever.invoke(question)

    def rag_summarize(self, question):
        context_docs = self.retriever_docs(question)
        context =''
        counter = 0
        for doc in context_docs:
            context += f'参考资料{counter}: 内容{doc.page_content} | 参考元数据： {doc.metadata} \n'
            counter += 1
        print( 'context',context)
        return self.chain.invoke({
            "input": question,
            "context": context
        })



if __name__ == '__main__':
    rag = RagService()
    print(rag.rag_summarize('如何清洗'))

