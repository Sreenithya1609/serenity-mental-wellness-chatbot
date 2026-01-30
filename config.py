import os
from dotenv import load_dotenv

load_dotenv()

class ChatbotConfig:
    # LLM Configuration
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    MODEL_NAME = os.getenv("MODEL_NAME", "gpt-3.5-turbo")
    MAX_TOKENS = int(os.getenv("MAX_TOKENS", "150"))
    TEMPERATURE = float(os.getenv("TEMPERATURE", "0.7"))
    
    # Demo Mode (when API is unavailable)
    DEMO_MODE = os.getenv("DEMO_MODE", "false").lower() == "true"
    
    # Mental Health Chatbot Personality
    SYSTEM_PROMPT = os.getenv("SYSTEM_PROMPT", 
        "You are a compassionate AI mental health companion named Serenity. "
        "You provide empathetic, supportive responses while maintaining professional boundaries. "
        "You help users with emotional check-ins, mood tracking, and wellness tips. "
        "Always encourage professional help for serious mental health concerns. "
        "Be warm, understanding, and non-judgmental in all interactions. "
        "Focus on active listening, validation, and gentle guidance."
    )
    
    # UI Configuration
    CHATBOT_NAME = os.getenv("CHATBOT_NAME", "Serenity - Mental Wellness Companion")
    THEME_COLOR = os.getenv("THEME_COLOR", "#6B73FF")
    
    # Server Configuration
    HOST = os.getenv("HOST", "127.0.0.1")
    PORT = int(os.getenv("PORT", "8000"))