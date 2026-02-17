import streamlit as st
from gpt4all import GPT4All
import tiktoken

st.set_page_config(
    page_title="MentorGPT",
    page_icon="",
    layout="centered"
)

st.title("MentorGPT")
st.write(
    "MentorGPT is your personal AI tutor. "
    "Choose how deep you want to go, ask questions freely, and learn at your own pace."
)

with st.sidebar:
    st.header("Learning Preferences")

    difficulty = st.selectbox(
        "Explanation level",
        ["Beginner", "Intermediate", "Advanced"],
        help="Controls how detailed and technical the explanation will be"
    )

    response_length = st.slider(
        "Response length",
        min_value=100,
        max_value=400,
        step=50,
        value=200,
        help="Approximate number of tokens per response"
    )

    st.divider()
    st.caption("All responses run locally using GPT4All")

SYSTEM_PROMPT = f"""
You are MentorGPT, a friendly and patient AI tutor.

Teaching style:
- Adjust explanations for a {difficulty.lower()} learner
- Use clear structure and examples
- Avoid unnecessary jargon
- Be encouraging and calm
- Prefer clarity over verbosity
"""

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hi! I’m MentorGPT \nWhat would you like to learn today?"
        }
    ]

if "model" not in st.session_state:
    # Loaded once per session (important for performance)
    st.session_state.model = GPT4All(
        "mistral-7b-instruct-v0.1.Q4_0.gguf"
    )

for message in st.session_state.messages:
    st.chat_message(message["role"]).write(message["content"])

def estimate_tokens(messages):
    encoder = tiktoken.get_encoding("cl100k_base")
    return sum(len(encoder.encode(m["content"])) for m in messages)


user_input = st.chat_input("Ask a concept, topic, or question...")

if user_input:
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )
    st.chat_message("user").write(user_input)

    try:
        conversation = SYSTEM_PROMPT + "\n\n"

        for msg in st.session_state.messages:
            conversation += f"{msg['role']}: {msg['content']}\n"

        conversation += "assistant:"


        answer = st.session_state.model.generate(
            conversation,
            max_tokens=response_length
        )

        st.session_state.messages.append(
            {"role": "assistant", "content": answer}
        )
        st.chat_message("assistant").write(answer)

  
        token_count = estimate_tokens(st.session_state.messages)
        st.caption(f"Approximate tokens used in this session: {token_count}")

    except Exception as error:
        st.error(
            "Something went wrong while generating the response.\n\n"
            f"Details: {error}"
        )


if st.button("Export Conversation"):
    export_text = ""
    for msg in st.session_state.messages:
        export_text += f"{msg['role'].upper()}:\n{msg['content']}\n\n"

    st.download_button(
        label="Download chat as text file",
        data=export_text,
        file_name="mentor_gpt_conversation.txt",
        mime="text/plain"
    )
