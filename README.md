# MentorGPT  
*A locally running AI tutor built with Streamlit and GPT4All*

MentorGPT is a lightweight AI tutoring assistant that runs fully offline using GPT4All.  
It allows users to ask questions, control explanation depth, and export conversations — without relying on external APIs.

---

## Features

- Local LLM inference (no cloud API required)
- Adjustable learning difficulty (Beginner → Advanced)
- Customizable response length
- Session-based conversational memory
- Approximate token usage tracking
- Export chat as a text file
- Fully compatible with Windows

---

## Architecture Overview

### Frontend
- Streamlit chat interface
- Sidebar controls for learning preferences
- Session-based UI state management

### Backend
- GPT4All for local model inference
- Mistral 7B Instruct (quantized GGUF model)
- Structured system prompt for adaptive explanations

### Session Management
- `st.session_state` maintains chat memory
- Model is loaded once per session for efficiency

---

## How It Works

1. The user selects an explanation level (Beginner, Intermediate, Advanced).
2. A dynamic system prompt adjusts teaching style.
3. Conversation history is appended for contextual responses.
4. GPT4All generates an answer locally.
5. Chat history updates in real time.
6. The session can be exported as a text file.

All inference runs locally after the initial model download.


