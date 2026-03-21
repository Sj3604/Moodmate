import { useState, useEffect, useRef } from 'react';
import axios from 'axios';
import ChatBox from './components/ChatBox';
import EmotionIndicator from './components/EmotionIndicator';
import MusicSuggestions from './components/MusicSuggestions';
import EmotionHistoryChart from './components/EmotionHistoryChart';

// API base URL - empty string for relative calls on Vercel
const API_URL = ''; 


const emotionThemes = {
  Happy: 'bg-gradient-to-br from-yellow-200 via-amber-100 to-orange-100 text-amber-900 font-medium',
  'Super Excited': 'bg-gradient-to-br from-yellow-400 via-orange-300 to-pink-300 text-orange-950 font-bold',
  Sad: 'bg-gradient-to-br from-indigo-950 via-slate-900 to-blue-900 text-blue-100',
  Angry: 'bg-gradient-to-br from-red-950 via-rose-950 to-stone-900 text-red-50',
  Stressed: 'bg-gradient-to-br from-emerald-50 via-teal-100 to-cyan-50 text-teal-900',
  Emotional: 'bg-gradient-to-br from-purple-100 via-violet-200 to-indigo-100 text-indigo-900',
  Neutral: 'bg-gradient-to-br from-slate-50 via-gray-100 to-zinc-100 text-slate-900',
};

function App() {
  const [messages, setMessages] = useState([
    { id: 1, text: "Hi! I'm MoodMate. How are you feeling today?", sender: 'system' }
  ]);
  const [currentEmotion, setCurrentEmotion] = useState('Neutral');
  const [emotionHistory, setEmotionHistory] = useState([]);
  const [suggestions, setSuggestions] = useState(null);
  const [isTyping, setIsTyping] = useState(false);

  const handleSendMessage = async (text) => {
    // Add user message immediately
    const userMsg = { id: Date.now(), text, sender: 'user' };
    setMessages(prev => [...prev, userMsg]);
    setIsTyping(true);

    try {
      const response = await axios.post(`${API_URL}/analyze`, { text });
      const { emotion, response: aiResponseText } = response.data;
      
      setCurrentEmotion(emotion);
      setEmotionHistory(prev => [...prev.slice(-9), { emotion, timestamp: new Date().toLocaleTimeString() }]);
      
      const aiMsg = { id: Date.now() + 1, text: aiResponseText, sender: 'system' };
      setMessages(prev => [...prev, aiMsg]);
      
      // Fetch suggestions based on new emotion
      fetchSuggestions(emotion);
    } catch (error) {
      console.error('Error analyzing message:', error);
      const errorMsg = { id: Date.now() + 1, text: "I'm having trouble connecting to my server...", sender: 'system' };
      setMessages(prev => [...prev, errorMsg]);
    } finally {
      setIsTyping(false);
    }
  };

  const fetchSuggestions = async (emotion) => {
    try {
      const res = await axios.get(`${API_URL}/suggestions?emotion=${emotion}`);
      setSuggestions(res.data);
    } catch (err) {
      console.error("Failed to fetch suggestions", err);
    }
  };

  useEffect(() => {
    // Fetch initial suggestions for Neutral
    fetchSuggestions('Neutral');
  }, []);

  const themeClass = emotionThemes[currentEmotion] || emotionThemes.Neutral;

  return (
    <div className={`min-h-screen transition-colors duration-700 ease-in-out flex flex-col md:flex-row ${themeClass}`}>
      {/* Left section: Chat */}
      <div className="flex-1 flex flex-col h-screen max-h-screen p-4 md:p-8">
        <header className="mb-6 flex justify-between items-center bg-white/10 p-4 rounded-2xl backdrop-blur-md shadow-sm">
          <div>
            <h1 className="text-3xl font-extrabold tracking-tight">MoodMate </h1>
            <p className="opacity-80 text-sm mt-1">Emotion-Based Chat AI</p>
          </div>
          <EmotionIndicator emotion={currentEmotion} />
        </header>

        <main className="flex-1 overflow-hidden flex flex-col bg-white/5 backdrop-blur-lg rounded-3xl shadow-xl border border-white/10">
          <ChatBox 
            messages={messages} 
            onSendMessage={handleSendMessage} 
            isTyping={isTyping} 
            emotion={currentEmotion} 
          />
        </main>
      </div>

      {/* Right section: Sidebar for Suggestions */}
      <div className="md:w-80 w-full p-4 md:p-8 md:pl-0 flex flex-col gap-4 overflow-y-auto">
        <MusicSuggestions suggestions={suggestions} emotion={currentEmotion} />
        <EmotionHistoryChart history={emotionHistory} />
      </div>
    </div>
  );
}

export default App;
