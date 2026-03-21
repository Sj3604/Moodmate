import traceback
import random
from flask import Flask, request, jsonify
from flask_cors import CORS

try:
    from transformers import pipeline
    print("Loading HuggingFace model 'j-hartmann/emotion-english-distilroberta-base'...")
    emotion_classifier = pipeline("text-classification", model="j-hartmann/emotion-english-distilroberta-base", top_k=1)
    USE_HUGGINGFACE = True
except Exception as e:
    print(f"Transformers not available, falling back to TextBlob. Error: {e}")
    from textblob import TextBlob
    USE_HUGGINGFACE = False

app = Flask(__name__)
CORS(app)

# Mapping from HuggingFace emotions to the 5 requested ones:
# HF: anger, disgust, fear, joy, neutral, sadness, surprise
# Requested: Happy, Sad, Angry, Stressed, Neutral
EMOTION_MAPPING = {
    "joy": "Happy",
    "sadness": "Sad",
    "anger": "Angry",
    "fear": "Stressed",
    "disgust": "Stressed",
    "surprise": "Neutral",
    "neutral": "Neutral"
}

def analyze_emotion_hf(text):
    result = emotion_classifier(text)
    # result is like [[{'label': 'joy', 'score': 0.99}]]
    label = result[0][0]['label']
    return EMOTION_MAPPING.get(label, "Neutral")

def analyze_emotion_textblob(text):
    blob = TextBlob(text)
    polarity = blob.sentiment.polarity
    lower_text = text.lower()
    
    # Keyword heuristics for specific moods override general polarity
    if any(word in lower_text for word in ["excited", "thrilled", "can't wait", "amazing", "so happy", "wonderful", "celebrate"]):
        return "Super Excited"
    if any(word in lower_text for word in ["emotional", "touched", "crying", "tears", "moved", "melancholy", "nostalgic"]):
        return "Emotional"
    if any(word in lower_text for word in ["angry", "mad", "furious", "hate", "rage", "annoyed"]):
        return "Angry"
    if any(word in lower_text for word in ["stress", "overwhelm", "anxious", "panic", "tired", "worried"]):
        return "Stressed"
    
    if polarity > 0.5:
        return "Super Excited"
    elif polarity > 0.1:
        return "Happy"
    elif polarity < -0.3:
        return "Sad"
    else:
        return "Neutral"

def get_ai_response(emotion, text=""):
    responses = {
        "Super Excited": [
            "WOW! That is absolutely incredible! I'm so hyped for you! ✨🎉",
            "That's fantastic news! Your energy is absolutely radiant right now! 🌟",
            "I'm literally jumping for joy with you! Tell me more about what's making you so happy! 🌈",
            "Incredible! This is definitely a moment to celebrate! 🎊"
        ],
        "Happy": [
            "That's awesome! Keep riding that wave of positivity! 😄",
            "So glad to hear that! Happiness looks good on you. ✨",
            "It sounds like you're having a great day! What's been the best part so far? ☀️",
            "I love this energy! What a wonderful vibe you've got! 🌸"
        ],
        "Emotional": [
            "It's beautiful to feel so deeply. Take a moment to just sit with these feelings. 🕯️",
            "Feeling things deeply is a gift, even if it feels heavy sometimes. I'm here. 🌊",
            "It's okay to let it all out. Your emotions are valid and important. ❤️",
            "Deep connections and deep feelings are what make us human. I'm listening. 🕊️"
        ],
        "Sad": [
            "I’m here for you 💙. It's okay to feel this way. Take your time.",
            "Sending you a huge virtual hug. Things will get brighter, I promise. ✨",
            "I'm sorry you're feeling down. Remember that it's okay to not be okay sometimes. 🌙",
            "I'm listening. If you need to vent or just want someone to be here, I've got you. 🕯️"
        ],
        "Angry": [
            "Take a deep breath... Let's try to let that energy out slowly. 🌿",
            "It's completely normal to feel frustrated. I'm here if you want to vent. 😤",
            "Take a moment to step back. You're stronger than whatever is upsetting you. 💪",
            "Anger can be a powerful messenger. What do you think your feelings are telling you? 🌋"
        ],
        "Stressed": [
            "Everything will be okay. Give yourself a moment to relax and just breathe. 💆‍♀️",
            "One step at a time. You've got this, but don't forget to take a break. ⏳",
            "The weights you're carrying are heavy. Let's try to lighten them together. ☁️",
            "Breathe in for four, hold for four, out for four. You're doing great. 🌬️"
        ],
        "Neutral": [
            "I'm listening. How's your day going? 💭",
            "Sometimes a quiet day is exactly what we need. Anything on your mind? 🍃",
            "Just checking in—how are you really feeling right now? 😊",
            "I'm here for you, whether you want to talk or just enjoy the quiet. ✨"
        ]
    }
    
    emotion_list = responses.get(emotion, ["I'm here for you! ✨"])
    reply = random.choice(emotion_list)
    
    # Keyword-based tailoring
    lower_text = text.lower()
    if "work" in lower_text or "job" in lower_text or "office" in lower_text:
        if emotion == "Stressed":
            reply += " Work can be really demanding sometimes. Don't forget that your well-being comes first. 🏢"
        elif emotion == "Angry":
            reply += " Work frustrations can be so draining. I hope things settle down soon. 💼"
    elif "test" in lower_text or "exam" in lower_text or "study" in lower_text:
        if emotion == "Stressed":
            reply += " Exams are tough, but you've prepared for this! You're more than your grades. 📖"
        elif emotion == "Happy" or emotion == "Super Excited":
            reply += " That's great! All that hard work is paying off! 🎓"
    elif "friend" in lower_text or "family" in lower_text or "someone" in lower_text:
        if emotion == "Sad":
            reply += " Relationships are complex. It's okay to feel hurt. I'm here to listen. 🤝"
        elif emotion == "Happy":
            reply += " It's so nice to have good people around you! 💛"
            
    return reply

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.json
    if not data or 'text' not in data:
        return jsonify({"error": "No text provided"}), 400
    
    text = data['text']
    try:
        if USE_HUGGINGFACE:
            emotion = analyze_emotion_hf(text)
        else:
            emotion = analyze_emotion_textblob(text)
        
        reply = get_ai_response(emotion, text)
        return jsonify({
            "emotion": emotion,
            "response": reply
        })
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e), "emotion": "Neutral", "response": "I'm sorry, I'm having trouble understanding right now."}), 500

@app.route('/suggestions', methods=['GET'])
def suggestions():
    emotion = request.args.get('emotion', 'Neutral')
    
    # Pre-defined playlists and suggestions
    suggestion_data = {
        "Super Excited": [
            {
                "music_label": "High Energy Hits ⚡",
                "url": "https://music.youtube.com/playlist?list=RDCLAK5uy_l7N77QY4B-Vv7G8v7P9Q9L7y7x7w7v7u",
                "text": "Energy is contagious! Channel this excitement into something creative!"
            },
            {
                "music_label": "Celebration Mode 🎊",
                "url": "https://music.youtube.com/playlist?list=RDCLAK5uy_n9F_S_P45-q_yH37L6j4-4f0-D3H8A",
                "text": "This is a big win! Maybe reach out to a friend and share the good news!"
            }
        ],
        "Happy": [
            {
                "music_label": "Upbeat Party Hits 🕺",
                "url": "https://music.youtube.com/playlist?list=RDCLAK5uy_m6l-v1A-I716u81Cg3FfG8q43fB_VvC7I",
                "text": "Go out, celebrate, or maybe just dance around your room!"
            },
            {
                "music_label": "Sunny Morning Vibes ☀️",
                "url": "https://music.youtube.com/playlist?list=RDCLAK5uy_k6l4O6l-O5Y7V6_B8U5J5A3G4H2I1B0V",
                "text": "Smile at a stranger today—spread that positive mood around!"
            }
        ],
        "Emotional": [
            {
                "music_label": "Deep & Soulful 🎻",
                "url": "https://music.youtube.com/playlist?list=RDCLAK5uy_l7N77QY4B-Vv7G8v7P9Q9L7y7x7w7v7u",
                "text": "Listen to the music and let your thoughts flow without judgment."
            },
            {
                "music_label": "Poetic Reflection 📖",
                "url": "https://music.youtube.com/playlist?list=RDCLAK5uy_nL3j0H3a-eN-U3Z-7q-V-w-U-Y-X",
                "text": "Journaling might help capture these deep feelings. You have a lot of depth."
            }
        ],
        "Sad": [
            {
                "music_label": "Lofi & Chill 🌧️",
                "url": "https://music.youtube.com/playlist?list=PL4fGSI1pDJn6jWnvvEdfuS3X4uYp1oZk1",
                "text": "Grab a warm blanket, a hot cup of tea, and take it easy."
            },
            {
                "music_label": "Comforting Melodies 🍵",
                "url": "https://music.youtube.com/playlist?list=RDCLAK5uy_n6u8_N8u_m_i_V_G_f_O_P_I",
                "text": "It's okay to stay in tonight. Small comforts are the best medicine."
            }
        ],
        "Angry": [
            {
                "music_label": "Peaceful Piano 🎹",
                "url": "https://music.youtube.com/playlist?list=RDCLAK5uy_mfv0MpjC19f8X4G4N4C4X_C8U1F5C01A",
                "text": "Unplug for a bit. Try drinking some water and doing some deep breathing."
            },
            {
                "music_label": "Nature Sounds 🍃",
                "url": "https://music.youtube.com/playlist?list=RDCLAK5uy_m-H-V-Y-H-W-A-O-I-P-L",
                "text": "Try a power wash or a quick walk to burn off that extra energy."
            }
        ],
        "Stressed": [
            {
                "music_label": "Meditation Oasis 🧘",
                "url": "https://music.youtube.com/playlist?list=RDCLAK5uy_k6l4O6l-O5Y7V6_B8U5J5A3G4H2I1B0V",
                "text": "Step away from the screen for 5 minutes. Stretch your neck and shoulders."
            },
            {
                "music_label": "Focus & Calm 🌊",
                "url": "https://music.youtube.com/playlist?list=RDCLAK5uy_lM-H-O-I-P-L-A-N-E-T",
                "text": "Write a 'Done List' instead of a 'To-Do List' to see how much you've achieved."
            }
        ],
        "Neutral": [
            {
                "music_label": "Chill Mix ☕",
                "url": "https://music.youtube.com/playlist?list=RDCLAK5uy_k6l-N6-O5Y7V6_B8U5J5A3G4H2I1B0V",
                "text": "Keep doing what you're doing, and remember to stay hydrated!"
            },
            {
                "music_label": "Daily Discovery 🔍",
                "url": "https://music.youtube.com/playlist?list=RDCLAK5uy_m-L-W-I-N-D-O-W",
                "text": "How about trying a new hobby or reading something light today?"
            }
        ]
    }
    
    emotion_suggestions = suggestion_data.get(emotion, suggestion_data["Neutral"])
    return jsonify(random.choice(emotion_suggestions))

if __name__ == '__main__':
    app.run(port=5000, debug=True)
