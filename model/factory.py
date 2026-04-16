import os
from abc import ABC, abstractmethod
from typing import  Optional
from langchain_core.embeddings import  Embeddings
from  langchain_community.chat_models.tongyi import BaseChatModel, ChatTongyi
from langchain_community.embeddings import  DashScopeEmbeddings
from utils.config_handler import  rag_conf
import streamlit as st

class BaseFactory(ABC):
    @abstractmethod
    def generator(self)-> Optional | BaseChatModel | Embeddings:
        pass

class ChatModelFactory(BaseFactory):
    def generator(self)-> Optional | BaseChatModel | Embeddings:
        return ChatTongyi(model=rag_conf['chat_model_name'], dashscope_api_key= st.secrets.get("QIANWEN_API_KEY") or os.environ.get("QIANWEN_API_KEY"))

class EmbeddingFactory(BaseFactory):
    def generator(self)-> Optional | BaseChatModel | Embeddings:
        return DashScopeEmbeddings(dashscope_api_key=st.secrets.get("QIANWEN_API_KEY") or os.environ.get("QIANWEN_API_KEY"), model=rag_conf['embedding_model_name'])


chat_model = ChatModelFactory().generator()
embedding_model = EmbeddingFactory().generator()
