import traceback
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

def get_ai_response(emotion):
    responses = {
        "Super Excited": "WOW! That is absolutely incredible! I'm so hyped for you! ✨🎉",
        "Happy": "That's awesome! Keep riding that wave of positivity! 😄",
        "Emotional": "It's beautiful to feel so deeply. Take a moment to just sit with these feelings. 🕯️",
        "Sad": "I’m here for you 💙. It's okay to feel this way. Take your time.",
        "Angry": "Take a deep breath... Let's try to let that energy out slowly. 🌿",
        "Stressed": "Everything will be okay. Give yourself a moment to relax and just breathe. 💆‍♀️",
        "Neutral": "I'm listening. How's your day going? 💭"
    }
    return responses.get(emotion, "I'm here for you! ✨")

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
        
        reply = get_ai_response(emotion)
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
        "Super Excited": {
            "music_label": "High Energy Hits ⚡",
            "url": "https://music.youtube.com/playlist?list=RDCLAK5uy_l7N77QY4B-Vv7G8v7P9Q9L7y7x7w7v7u", # YT Music High Energy
            "text": "Energy is contagious! Channel this excitement into something creative!"
        },
        "Happy": {
            "music_label": "Upbeat Party Hits 🕺",
            "url": "https://music.youtube.com/playlist?list=RDCLAK5uy_m6l-v1A-I716u81Cg3FfG8q43fB_VvC7I", # YT Music Happy Hits
            "text": "Go out, celebrate, or maybe just dance around your room!"
        },
        "Emotional": {
            "music_label": "Deep & Soulful 🎻",
            "url": "https://music.youtube.com/playlist?list=RDCLAK5uy_l7N77QY4B-Vv7G8v7P9Q9L7y7x7w7v7u", # Placeholder Deep Soulful
            "text": "Listen to the music and let your thoughts flow without judgment."
        },
        "Sad": {
            "music_label": "Lofi & Chill 🌧️",
            "url": "https://music.youtube.com/playlist?list=PL4fGSI1pDJn6jWnvvEdfuS3X4uYp1oZk1", # YT Music Lofi
            "text": "Grab a warm blanket, a hot cup of tea, and take it easy."
        },
        "Angry": {
            "music_label": "Peaceful Piano 🎹",
            "url": "https://music.youtube.com/playlist?list=RDCLAK5uy_mfv0MpjC19f8X4G4N4C4X_C8U1F5C01A", # YT Music Relaxing
            "text": "Unplug for a bit. Try drinking some water and doing some deep breathing."
        },
        "Stressed": {
            "music_label": "Meditation Oasis 🧘",
            "url": "https://music.youtube.com/playlist?list=RDCLAK5uy_k6l4O6l-O5Y7V6_B8U5J5A3G4H2I1B0V", # YT Music Meditation
            "text": "Step away from the screen for 5 minutes. Stretch your neck and shoulders."
        },
        "Neutral": {
            "music_label": "Chill Mix ☕",
            "url": "https://music.youtube.com/playlist?list=RDCLAK5uy_k6l-N6-O5Y7V6_B8U5J5A3G4H2I1B0V", # YT Music Chill
            "text": "Keep doing what you're doing, and remember to stay hydrated!"
        }
    }
    
    return jsonify(suggestion_data.get(emotion, suggestion_data["Neutral"]))

if __name__ == '__main__':
    app.run(port=5000, debug=True)
