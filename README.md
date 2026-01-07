# LangGraph-Learn

This project demonstrates basic usage of LangGraph for building chatbots and conversational agents using Python.

## Project Structure

- `chat.py` and `chat_2.py`: Example scripts for chat functionality.
- `chatbot_checkpoint.py`: Shows how to use LangGraph with MongoDB checkpointing to save conversation state.
- `requirements.txt`: Lists Python dependencies required for this project.

## Features

- **Chatbot Implementation**: Uses LangGraph and LangChain to build a simple chatbot.
- **Checkpointing**: Integrates MongoDB to save and restore conversation state.
- **Modular Design**: Each script demonstrates a different aspect of LangGraph usage.

## Getting Started

1. **Install dependencies**
   ```sh
   pip install -r requirements.txt
   ```

2. **Set up MongoDB** (for checkpointing)
   - Make sure MongoDB is running locally on your machine.
   - Default URI used: `mongodb://127.0.0.1:27017/langgraph`

3. **Run a chatbot example**
   ```sh
   python chatbot_checkpoint.py
   ```

## Requirements

- Python 3.8+
- MongoDB (for checkpointing)

## How it works

- The chatbot receives messages and responds using a language model (e.g., OpenAI GPT).
- Conversation state can be saved to MongoDB, allowing you to resume conversations.
- Example scripts show how to build and run chatbots with and without checkpointing.

## Customization

- You can modify the chatbot logic in `chatbot_checkpoint.py` or other scripts to suit your needs.
- Change the MongoDB URI if your database is hosted elsewhere.

## License

This project is for educational purposes.
