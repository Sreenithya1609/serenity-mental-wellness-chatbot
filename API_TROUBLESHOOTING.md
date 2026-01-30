# OpenAI API Troubleshooting Guide

## 🚨 Common Issue: "Exceeded Current Quota"

This error means your OpenAI API key has reached its usage limit or billing quota.

## 🔧 Solutions:

### **Option 1: Fix Your OpenAI Account**
1. **Check Your Account**: Visit [OpenAI Platform](https://platform.openai.com/account/billing)
2. **View Usage**: Check your current usage and limits
3. **Add Payment Method**: Add a credit card if you haven't already
4. **Increase Limits**: Request higher rate limits if needed
5. **Wait for Reset**: Free tier limits reset monthly

### **Option 2: Use Demo Mode (Current Setup)**
Your chatbot now has a **demo mode** that works without API calls!

**To Enable Demo Mode:**
```env
DEMO_MODE=true
```

**To Disable Demo Mode:**
```env
DEMO_MODE=false
```

### **Option 3: Alternative API Keys**
- Create a new OpenAI account with a different email
- Use a different API provider (Anthropic, Cohere, etc.)
- Try OpenAI's free tier with a new account

## 🧠 Demo Mode Features

Even without the API, your mental wellness chatbot still provides:

✅ **Mood Detection**: Recognizes emotional states from messages  
✅ **Wellness Tips**: Personalized coping strategies  
✅ **Mood Tracking**: Log and track emotional patterns  
✅ **Crisis Resources**: Always available mental health support  
✅ **Privacy Protection**: Anonymous sessions and data deletion  
✅ **Empathetic Responses**: Pre-written therapeutic responses  

## 🎯 Testing Your Chatbot

**Try these phrases to test mood detection:**
- "I'm feeling really anxious about work"
- "I've been sad all day"
- "I'm so stressed out"
- "I'm actually feeling pretty happy today"

**Test the features:**
- Use the mood tracker buttons
- Try the daily check-in
- Access crisis resources
- Clear chat for privacy

## 🔄 Switching Back to API Mode

When your OpenAI quota is restored:

1. **Update .env file:**
   ```env
   DEMO_MODE=false
   ```

2. **Restart the server:**
   ```bash
   python main.py
   ```

3. **Test with a simple message** to ensure API connectivity

## 💡 Cost Management Tips

- **Monitor Usage**: Check your OpenAI dashboard regularly
- **Set Limits**: Configure usage limits in your OpenAI account
- **Use Shorter Responses**: Reduce MAX_TOKENS to save costs
- **Cache Responses**: For repeated testing, use demo mode

## 🆘 Still Having Issues?

1. **Check API Key**: Ensure it's correctly set in .env
2. **Verify Account**: Log into OpenAI platform
3. **Contact OpenAI**: Reach out to their support team
4. **Use Demo Mode**: Continue testing all features without API calls

---

**Remember**: Your mental wellness chatbot is fully functional even in demo mode! All the therapeutic features, mood tracking, and privacy protections work perfectly without the API.