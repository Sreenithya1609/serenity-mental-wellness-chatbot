from fastapi import FastAPI, Request, Form, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import uvicorn
from chatbot import MentalWellbeingChatbot
from config import ChatbotConfig
import uuid

app = FastAPI(title="Serenity - Mental Wellness Chatbot")
templates = Jinja2Templates(directory="templates")

# Initialize mental health chatbot
bot = MentalWellbeingChatbot()
config = ChatbotConfig()

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """Serve the main chat interface"""
    # Generate session ID for privacy
    session_id = str(uuid.uuid4())
    return templates.TemplateResponse("index.html", {
        "request": request,
        "chatbot_name": config.CHATBOT_NAME,
        "theme_color": config.THEME_COLOR,
        "session_id": session_id
    })

@app.post("/chat")
async def chat(message: str = Form(...), session_id: str = Form("default")):
    """Handle chat messages with mental health features"""
    if not message.strip():
        return {"error": "Message cannot be empty"}
    
    response_data = await bot.get_response(message, session_id)
    
    # Add user message to response for frontend
    response_data["user_message"] = message
    response_data["history"] = bot.get_history(session_id)
    
    return response_data

@app.post("/log-mood")
async def log_mood(mood: str = Form(...), notes: str = Form(""), session_id: str = Form("default")):
    """Manual mood logging endpoint"""
    if mood not in ["happy", "sad", "anxious", "stressed", "angry", "neutral"]:
        raise HTTPException(status_code=400, detail="Invalid mood")
    
    wellness_tip = bot.log_mood_manually(mood, notes, session_id)
    
    return {
        "message": f"Mood '{mood}' logged successfully",
        "wellness_tip": wellness_tip,
        "mood": mood
    }

@app.get("/mood-trend")
async def get_mood_trend(session_id: str, days: int = 7):
    """Get mood trend for visualization"""
    user_id = bot._get_user_id(session_id)
    trend = bot.mood_tracker.get_mood_trend(user_id, days)
    return {"mood_trend": trend}

@app.post("/daily-checkin")
async def daily_checkin(session_id: str = Form(...)):
    """Mark daily check-in as completed"""
    user_id = bot._get_user_id(session_id)
    bot.mark_daily_checkin(user_id)
    return {"message": "Daily check-in completed"}

@app.post("/clear")
async def clear_chat(session_id: str = Form("default")):
    """Clear chat history for privacy"""
    bot.clear_history(session_id)
    return {"message": "Chat history cleared for privacy"}

@app.get("/history")
async def get_history(session_id: str = "default"):
    """Get chat history"""
    return {"history": bot.get_history(session_id)}

@app.get("/crisis-resources")
async def crisis_resources():
    """Provide crisis support resources"""
    resources = {
        "crisis_lines": [
            {"name": "National Suicide Prevention Lifeline", "number": "988", "available": "24/7"},
            {"name": "Crisis Text Line", "number": "Text HOME to 741741", "available": "24/7"},
            {"name": "SAMHSA National Helpline", "number": "1-800-662-4357", "available": "24/7"}
        ],
        "online_resources": [
            {"name": "Mental Health America", "url": "https://www.mhanational.org"},
            {"name": "National Alliance on Mental Illness", "url": "https://www.nami.org"},
            {"name": "Psychology Today Therapist Finder", "url": "https://www.psychologytoday.com"}
        ]
    }
    return resources

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host=config.HOST,
        port=config.PORT,
        reload=True
    )