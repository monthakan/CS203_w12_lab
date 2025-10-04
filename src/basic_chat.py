"""
Basic Chat Application with LiteLLM
A simple chat interface demonstrating LLM integration with Streamlit

ออกแบบหน้าweb -> ทำจากบนลงล่าง , ซ้าย ไปขวา
"""


import streamlit as st
import sys
import os
import datetime
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))
from utils.llm_client import LLMClient, get_available_models # Import LLM client and model retrieval function (from utils/llm_client.py -> อีกไฟล์ที่เราสร้างขึ้นมา)

def init_session_state():
    """Initialize session state variables"""
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "llm_client" not in st.session_state:
        st.session_state.llm_client = None


def display_chat_messages(): #add timestamps
    """Display chat messages"""

    # Display it in your Streamlit app
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            #st.write(f"send at : {message_time}")
            if "time" in message: #show history time if exists
                message_time = message["time"]
                st.markdown(
                    f"{message['content']}  \n"
                    f"<span style='color:gray; font-size:12px;'>🕒🧙🏻{message_time}</span>",
                    unsafe_allow_html=True
                )
            else: #ถ้า message นั้นไม่มี key "time" (เช่น ข้อความเก่า ๆ ที่บันทึกก่อนจะมีการเพิ่มระบบ timestamp)
                #message_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                st.markdown(
                    f"{message['content']}  \n"
                    f"<span style='color:gray; font-size:12px;'>🕒💻 old time</span>",
                    unsafe_allow_html=True
                    )

            # message_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            #st.markdown(f"send at : {message['time']}")

def main():
    st.set_page_config( #for displaying the page
        page_title="Basic Chat App", # Set the page title
        page_icon="💬",
        layout="wide"
    )

    st.title("💬 Basic Chat Application")
    st.markdown(
        "A simple chat interface using LiteLLM - Perfect starter code for LLM projects!")

    # Initialize session state
    init_session_state()

    # Sidebar configuration panel
    with st.sidebar:
        st.header("⚙️ Configuration")

        # Model selection
        available_models = get_available_models()
        selected_model = st.selectbox(
            "Select Model",
            available_models, # Fetch available models -> รายชื่อโมเดลสามารถเพิ่มเติมได้ในไฟล์ utils/llm_client.py
            index=0,
            help="Choose the language model to use"
        )

        # Temperature slider
        temperature = st.slider(
            "Temperature",
            min_value=0.0,
            max_value=2.0,
            value=0.7,
            step=0.1,
            help="Controls randomness in responses"
        )

        # Max tokens
        max_tokens = st.slider(
            "Max Tokens",
            min_value=50,
            max_value=4000,
            value=1000,
            step=50,
            help="Maximum length of response"
        )

        # Initialize LLM client
        if st.button("Initialize Model") or st.session_state.llm_client is None: # Initialize model on button click or if not already initialized
            with st.spinner("Initializing model..."):
                st.session_state.llm_client = LLMClient(
                    model=selected_model, #set up model
                    temperature=temperature,
                    max_tokens=max_tokens
                )
            st.success(f"Model {selected_model} initialized!")

        st.divider()

        # Clear chat button
        if st.button("🗑️ Clear Chat", type="secondary"):
            st.session_state.messages = []
            st.rerun()


        # Model info
        st.subheader("📊 Model Info")
        if st.session_state.llm_client:
            st.write(f"**Model:** {st.session_state.llm_client.model}")
            st.write(
                f"**Temperature:** {st.session_state.llm_client.temperature}")
            st.write(
                f"**Max Tokens:** {st.session_state.llm_client.max_tokens}")

        st.divider()
        st.markdown("### 📚 About")
        st.markdown("""
        This basic chat app demonstrates:
        - LiteLLM integration
        - Streamlit chat interface
        - Session state management
        - Model configuration
        **For Students:**
        - Modify the prompt handling
        - Add system messages
        - Implement chat history persistence
        - Add response streaming
        """)

    # Main chat interface
    if not st.session_state.llm_client:
        st.warning("⚠️ Please initialize a model in the sidebar first!")
        return

    # Display existing chat messages
    display_chat_messages()

    # Chat input -> edit here about timestamps
    if prompt := st.chat_input("Type your message here..."):
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt, "time": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")}) # Append current time to message

        # Display user message
        with st.chat_message("user"):
            st.markdown(f"{prompt} \n<span style='color:gray; font-size:12px;'>🕒 {st.session_state.messages[-1]['time']}</span>", unsafe_allow_html=True) #

        # Generate and display assistant response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                # Prepare messages for LLM
                messages = [{"role": msg["role"], "content": msg["content"]} #bc. times update every second -> จะใส่ตรงนี้ไม่ได้เพราะมันจะโชว์เวลาที่ส่งข้อความไปประมวลผล ไม่ใช่เวลาที่llm ตอบ
                            for msg in st.session_state.messages]

                # Get response from LLM
                response = st.session_state.llm_client.chat(messages) #call chat function from llm_client.py

                # Display response
                timeworks = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S") #get current time of assistant response
                st.markdown(f"{response}  \n<span style='color:gray; font-size:12px;'>🕒{timeworks}</span>", unsafe_allow_html=True) ##bc. times update every second -> show current jing

                # Add assistant response to chat history
                st.session_state.messages.append(
                    {"role": "assistant", "content": response, "time": timeworks}) # Append current time to assistant message


if __name__ == "__main__":
    main()
