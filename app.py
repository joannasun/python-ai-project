import streamlit as st
import time

from agent.react_agent import ReactAgent

st.title('智能机器人客服')
st.divider ()

if 'agent' not in st.session_state:
    st.session_state.agent = ReactAgent()
if 'message' not in st.session_state:
    st.session_state.message = []

for msg in st.session_state.message:
    st.chat_message(msg["role"]).write(msg["content"])
prompt = st.chat_input("请输入问题")
if prompt:
    st.chat_message("user").write(prompt)
    st.session_state['message'].append({"role": "user", "content": prompt})

    with st.spinner(text="正在思考..."):
        res_stream = st.session_state['agent'].execute_stream(prompt)

        res_msg = []
        def capture(generator, cache_list):
            for chunk in generator:
                cache_list.append(chunk)
                for char in chunk:
                    time.sleep(0.01)
                    yield  char

        st.chat_message("assistant").write_stream(capture(res_stream, res_msg))
        st.session_state['message'].append({"role": "assistant", "content": res_msg[-1]})
        st.rerun ()