import openai
from typing import List, Dict, Optional
from datetime import datetime, date
import json
import hashlib
from config import ChatbotConfig

class MoodTracker:
    def __init__(self):
        self.moods = {}
        self.wellness_tips = {
            "anxious": [
                "Try the 4-7-8 breathing technique: inhale for 4, hold for 7, exhale for 8",
                "Ground yourself using the 5-4-3-2-1 technique: 5 things you see, 4 you touch, 3 you hear, 2 you smell, 1 you taste",
                "Consider taking a short walk or doing gentle stretching"
            ],
            "sad": [
                "It's okay to feel sad. Allow yourself to experience this emotion without judgment",
                "Try journaling about your feelings or talking to someone you trust",
                "Engage in a small act of self-care, like making your favorite tea or listening to calming music"
            ],
            "stressed": [
                "Take 5 minutes for deep breathing or meditation",
                "Break large tasks into smaller, manageable steps",
                "Consider what you can control vs. what you cannot, and focus on the former"
            ],
            "happy": [
                "That's wonderful! Consider sharing your joy with someone you care about",
                "Take a moment to appreciate what brought you this happiness",
                "Use this positive energy to do something kind for yourself or others"
            ],
            "neutral": [
                "Neutral feelings are completely normal and valid",
                "This might be a good time for gentle self-reflection or planning",
                "Consider doing something small that usually brings you joy"
            ]
        }
    
    def log_mood(self, user_id: str, mood: str, notes: str = ""):
        """Log user's mood with privacy protection"""
        today = date.today().isoformat()
        if user_id not in self.moods:
            self.moods[user_id] = {}
        
        self.moods[user_id][today] = {
            "mood": mood.lower(),
            "notes": notes,
            "timestamp": datetime.now().isoformat()
        }
    
    def get_mood_trend(self, user_id: str, days: int = 7) -> List[Dict]:
        """Get recent mood trend for user"""
        if user_id not in self.moods:
            return []
        
        recent_moods = []
        for date_str, mood_data in list(self.moods[user_id].items())[-days:]:
            recent_moods.append({
                "date": date_str,
                "mood": mood_data["mood"],
                "notes": mood_data.get("notes", "")
            })
        return recent_moods
    
    def get_wellness_tip(self, mood: str) -> str:
        """Get personalized wellness tip based on mood"""
        mood = mood.lower()
        tips = self.wellness_tips.get(mood, self.wellness_tips["neutral"])
        import random
        return random.choice(tips)

class MentalWellbeingChatbot:
    def __init__(self):
        self.config = ChatbotConfig()
        openai.api_key = self.config.OPENAI_API_KEY
        self.conversation_history = {}
        self.mood_tracker = MoodTracker()
        self.daily_checkins = {}
        
    def _get_user_id(self, session_data: str) -> str:
        """Generate anonymous user ID for privacy"""
        return hashlib.sha256(session_data.encode()).hexdigest()[:16]
    
    def _get_conversation_history(self, user_id: str) -> List[Dict]:
        """Get conversation history for specific user"""
        if user_id not in self.conversation_history:
            self.conversation_history[user_id] = []
        return self.conversation_history[user_id]
    
    def add_system_message(self, user_id: str):
        """Add system prompt to conversation history"""
        history = self._get_conversation_history(user_id)
        if not history or history[0]["role"] != "system":
            # Enhanced system prompt with mental health context
            enhanced_prompt = f"{self.config.SYSTEM_PROMPT}\n\n"
            
            # Add mood context if available
            recent_moods = self.mood_tracker.get_mood_trend(user_id, 3)
            if recent_moods:
                mood_context = "Recent mood context: " + ", ".join([f"{m['date']}: {m['mood']}" for m in recent_moods])
                enhanced_prompt += mood_context
            
            history.insert(0, {
                "role": "system",
                "content": enhanced_prompt
            })
    
    def add_message(self, user_id: str, role: str, content: str):
        """Add a message to user's conversation history"""
        history = self._get_conversation_history(user_id)
        history.append({
            "role": role,
            "content": content,
            "timestamp": datetime.now().isoformat()
        })
        
        # Keep conversation history manageable (last 15 messages + system)
        if len(history) > 16:
            history[:] = [history[0]] + history[-15:]
    
    def detect_mood_keywords(self, message: str) -> Optional[str]:
        """Detect mood from user message"""
        mood_keywords = {
            "anxious": ["anxious", "worried", "nervous", "panic", "fear", "scared"],
            "sad": ["sad", "depressed", "down", "blue", "unhappy", "crying"],
            "stressed": ["stressed", "overwhelmed", "pressure", "busy", "exhausted"],
            "happy": ["happy", "joy", "excited", "great", "wonderful", "amazing"],
            "angry": ["angry", "mad", "frustrated", "annoyed", "furious"]
        }
        
        message_lower = message.lower()
        for mood, keywords in mood_keywords.items():
            if any(keyword in message_lower for keyword in keywords):
                return mood
        return None
    
    def is_daily_checkin_due(self, user_id: str) -> bool:
        """Check if user needs daily check-in"""
        today = date.today().isoformat()
        return user_id not in self.daily_checkins or self.daily_checkins.get(user_id) != today
    
    def mark_daily_checkin(self, user_id: str):
        """Mark daily check-in as completed"""
        self.daily_checkins[user_id] = date.today().isoformat()
    
    def get_demo_response(self, user_message: str, detected_mood: str = None) -> str:
        """Generate demo responses when API is unavailable"""
        demo_responses = {
            "anxious": [
                "I hear that you're feeling anxious, and I want you to know that's completely valid. Anxiety can feel overwhelming, but you're not alone in this. Have you tried the 4-7-8 breathing technique? It can help calm your nervous system.",
                "Thank you for sharing that you're feeling anxious. It takes courage to acknowledge these feelings. Remember, anxiety is your mind's way of trying to protect you, even when it feels uncomfortable."
            ],
            "sad": [
                "I'm sorry you're feeling sad right now. Your feelings are completely valid, and it's okay to sit with this emotion. Sometimes sadness is our heart's way of processing important experiences.",
                "It sounds like you're going through a difficult time. Sadness can feel heavy, but please know that you don't have to carry this alone. Have you been able to reach out to anyone you trust?"
            ],
            "stressed": [
                "I can hear the stress in your message, and I want to acknowledge how challenging that must feel. Stress can be overwhelming, but there are ways to help manage it. What's been weighing on you most heavily?",
                "Stress can make everything feel more difficult. You're doing the best you can, and that's enough. Sometimes breaking things down into smaller, manageable steps can help."
            ],
            "happy": [
                "It's wonderful to hear some positivity in your message! I'm glad you're experiencing some happiness. These moments are precious - what's been bringing you joy lately?",
                "Your happiness is beautiful to witness. It's important to celebrate these positive moments, even the small ones. They remind us of our resilience and capacity for joy."
            ],
            "default": [
                "Thank you for sharing with me. I'm here to listen and support you through whatever you're experiencing. Your feelings and experiences are valid and important.",
                "I appreciate you taking the time to connect. How are you feeling today? Remember, there's no pressure to share more than you're comfortable with.",
                "It's good to hear from you. I'm here as a supportive companion on your mental wellness journey. What's on your mind today?",
                "I'm glad you're here. Taking time for mental health check-ins is an important act of self-care. How can I support you today?"
            ]
        }
        
        import random
        if detected_mood and detected_mood in demo_responses:
            return random.choice(demo_responses[detected_mood])
        else:
            return random.choice(demo_responses["default"])
    async def get_response(self, user_message: str, session_id: str = "default") -> Dict:
        """Get response from mental health chatbot"""
        try:
            user_id = self._get_user_id(session_id)
            self.add_system_message(user_id)
            
            # Detect mood from message
            detected_mood = self.detect_mood_keywords(user_message)
            
            # Check for daily check-in
            needs_checkin = self.is_daily_checkin_due(user_id)
            
            # Enhanced user message with context
            enhanced_message = user_message
            if detected_mood:
                enhanced_message += f" [Detected mood: {detected_mood}]"
            
            self.add_message(user_id, "user", enhanced_message)
            
            # Check if we should use demo mode or API
            if self.config.DEMO_MODE or not self.config.OPENAI_API_KEY:
                bot_response = self.get_demo_response(user_message, detected_mood)
            else:
                try:
                    # Use the older OpenAI syntax
                    response = await openai.ChatCompletion.acreate(
                        model=self.config.MODEL_NAME,
                        messages=self._get_conversation_history(user_id),
                        max_tokens=self.config.MAX_TOKENS,
                        temperature=self.config.TEMPERATURE
                    )
                    bot_response = response.choices[0].message.content.strip()
                except Exception as api_error:
                    # Fallback to demo mode if API fails
                    bot_response = f"I'm experiencing some technical difficulties with my AI connection, but I'm still here for you. {self.get_demo_response(user_message, detected_mood)}"
            
            self.add_message(user_id, "assistant", bot_response)
            
            # Prepare response with additional features
            response_data = {
                "bot_response": bot_response,
                "detected_mood": detected_mood,
                "wellness_tip": None,
                "needs_checkin": needs_checkin,
                "mood_trend": self.mood_tracker.get_mood_trend(user_id, 7)
            }
            
            # Add wellness tip if mood detected
            if detected_mood:
                response_data["wellness_tip"] = self.mood_tracker.get_wellness_tip(detected_mood)
                # Log the mood
                self.mood_tracker.log_mood(user_id, detected_mood, user_message[:100])
            
            return response_data
            
        except Exception as e:
            return {
                "bot_response": f"I'm here for you, but I'm experiencing some technical difficulties. Please know that your feelings are valid and if you need immediate support, consider reaching out to a mental health professional or crisis helpline. Error: {str(e)}",
                "error": str(e)
            }
    
    def log_mood_manually(self, mood: str, notes: str, session_id: str = "default"):
        """Allow manual mood logging"""
        user_id = self._get_user_id(session_id)
        self.mood_tracker.log_mood(user_id, mood, notes)
        return self.mood_tracker.get_wellness_tip(mood)
    
    def clear_history(self, session_id: str = "default"):
        """Clear conversation history for privacy"""
        user_id = self._get_user_id(session_id)
        if user_id in self.conversation_history:
            del self.conversation_history[user_id]
    
    def get_history(self, session_id: str = "default") -> List[Dict]:
        """Get conversation history without system message"""
        user_id = self._get_user_id(session_id)
        history = self._get_conversation_history(user_id)
        return [msg for msg in history if msg["role"] != "system"]