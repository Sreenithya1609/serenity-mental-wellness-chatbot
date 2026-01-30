# Serenity - Mental Wellness Chatbot 🧠💙

A specialized AI chatbot designed to support mental well-being through empathetic conversations, mood tracking, and personalized wellness guidance. Built with privacy-first principles and ethical AI practices.

## 🌟 Mental Health Features

### Core Capabilities
- **🤗 Empathetic Conversations**: Trained to provide compassionate, non-judgmental support
- **📊 Mood Tracking**: Log and track emotional states with personalized insights
- **📅 Daily Check-ins**: Gentle reminders for emotional self-reflection
- **💡 Wellness Tips**: Personalized coping strategies based on detected moods
- **🔒 Privacy Protection**: Anonymous sessions with secure data handling
- **🆘 Crisis Resources**: Quick access to professional mental health support

### Mood Detection & Support
- Automatically detects emotional states from conversation
- Provides contextual wellness tips for anxiety, stress, sadness, etc.
- Maintains conversation history with mood context
- Offers grounding techniques and coping strategies

### Privacy & Ethics
- ✅ Anonymous user sessions (no personal data stored)
- ✅ Encrypted conversation handling
- ✅ Clear boundaries about professional mental health care
- ✅ Crisis resource integration
- ✅ Ethical AI practices for sensitive conversations

## 🚀 Quick Start

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure Environment**
   ```bash
   copy .env.example .env
   ```
   Add your OpenAI API key to the `.env` file.

3. **Launch Serenity**
   ```bash
   python main.py
   ```

4. **Access the Interface**
   Visit `http://localhost:8000` for the full mental wellness experience.

## 🎨 Interface Features

### Main Chat Interface
- Warm, calming design with mental health focus
- Real-time mood detection indicators
- Integrated wellness tips display
- Privacy badge for user confidence

### Wellness Sidebar
- **Quick Mood Logger**: One-click mood tracking with notes
- **Daily Check-in Reminders**: Gentle prompts for self-reflection
- **Crisis Resources**: Immediate access to professional help
- **Privacy Assurance**: Clear data handling information

## 🔧 API Endpoints

### Chat & Conversation
- `POST /chat` - Send messages with mood detection
- `POST /clear` - Clear conversation (privacy protection)
- `GET /history` - Retrieve conversation history

### Mental Health Features
- `POST /log-mood` - Manual mood logging with notes
- `GET /mood-trend` - Retrieve mood patterns (7-day default)
- `POST /daily-checkin` - Complete daily wellness check-in
- `GET /crisis-resources` - Access mental health resources

## 🧠 Mood Detection System

### Supported Emotions
- **Anxious**: Triggers breathing exercises, grounding techniques
- **Sad**: Offers validation, self-care suggestions
- **Stressed**: Provides stress management strategies
- **Happy**: Encourages gratitude and positive reinforcement
- **Angry**: Suggests healthy expression and cooling techniques
- **Neutral**: Gentle check-ins and mindfulness prompts

### Wellness Tips Database
Each mood triggers personalized coping strategies:
- Breathing techniques for anxiety
- Grounding exercises for panic
- Self-care reminders for depression
- Stress management for overwhelm

## 🛡️ Privacy & Security

### Data Protection
- No personal information stored
- Anonymous session IDs using SHA-256 hashing
- Conversation history automatically limited
- Clear chat functionality for immediate deletion

### Ethical Boundaries
- Clear disclaimers about professional mental health care
- Crisis resource integration for emergencies
- Non-diagnostic, supportive approach only
- Encouragement of professional help when needed

## 🔧 Customization Options

### Personality Adjustment
```env
SYSTEM_PROMPT=Customize Serenity's therapeutic approach and communication style
```

### Appearance Customization
```env
CHATBOT_NAME=Your Wellness Companion Name
THEME_COLOR=#YourBrandColor
```

### LLM Configuration
```env
MODEL_NAME=gpt-4  # For enhanced empathy and understanding
MAX_TOKENS=200    # Longer responses for therapeutic conversations
TEMPERATURE=0.7   # Balanced creativity and consistency
```

## 🆘 Crisis Support Integration

### Immediate Resources
- **National Suicide Prevention Lifeline**: 988
- **Crisis Text Line**: Text HOME to 741741
- **SAMHSA National Helpline**: 1-800-662-4357

### Professional Referrals
- Psychology Today therapist finder integration
- Mental Health America resources
- NAMI (National Alliance on Mental Illness) support

## 📱 Mobile-Responsive Design

- Optimized for both desktop and mobile use
- Touch-friendly mood logging interface
- Accessible design following WCAG guidelines
- Offline-capable crisis resource access

## 🔮 Future Enhancements

- Integration with wearable devices for mood correlation
- Advanced analytics for mood pattern recognition
- Therapist dashboard for professional oversight
- Multi-language support for diverse communities
- Voice interaction capabilities

## ⚠️ Important Disclaimers

**Serenity is a supportive tool, not a replacement for professional mental health care.**

- For mental health emergencies, call 911 or visit your nearest emergency room
- This chatbot provides emotional support but cannot diagnose or treat mental health conditions
- Always consult with qualified mental health professionals for clinical concerns
- Crisis resources are available 24/7 through the integrated support system

## 📄 License & Ethics

MIT License - Built with ethical AI principles and responsible mental health practices.

**Remember**: Mental health support should be accessible, compassionate, and professional. Serenity aims to provide a safe space for emotional check-ins while always encouraging appropriate professional care when needed.