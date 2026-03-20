import { useState, useRef, useEffect } from 'react';
import { FiSend } from 'react-icons/fi';
import MessageBubble from './MessageBubble';

export default function ChatBox({ messages, onSendMessage, isTyping, emotion }) {
  const [input, setInput] = useState('');
  const messagesEndRef = useRef(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages, isTyping]);

  const handleSubmit = (e) => {
    e.preventDefault();
    if (input.trim()) {
      onSendMessage(input.trim());
      setInput('');
    }
  };

  // Dynamic button color based on emotion
  const btnGradient = {
    Happy: 'from-orange-400 to-yellow-400',
    'Super Excited': 'from-yellow-500 via-orange-500 to-pink-500',
    Sad: 'from-blue-600 to-indigo-600',
    Angry: 'from-red-600 to-rose-600',
    Stressed: 'from-teal-500 to-emerald-500',
    Emotional: 'from-purple-400 to-indigo-400',
    Neutral: 'from-gray-500 to-slate-500'
  }[emotion] || 'from-gray-500 to-slate-500';

  return (
    <div className="flex flex-col h-full w-full">
      <div className="flex-1 overflow-y-auto p-4 space-y-4">
        {messages.map((msg) => (
          <MessageBubble key={msg.id} text={msg.text} sender={msg.sender} emotion={emotion} />
        ))}
        {isTyping && (
          <div className="flex justify-start">
            <div className="bg-black/10 dark:bg-white/10 rounded-2xl px-4 py-3 text-sm animate-pulse">
              Typing...
            </div>
          </div>
        )}
        <div ref={messagesEndRef} />
      </div>

      <div className="p-4 bg-white/5 border-t border-white/10 backdrop-blur-sm">
        <form onSubmit={handleSubmit} className="flex gap-2">
          <input
            type="text"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            placeholder="Type your message..."
            className="flex-1 bg-white/20 dark:bg-black/20 text-inherit placeholder:opacity-70 px-4 py-3 rounded-full outline-none focus:ring-2 ring-white/50 transition-all border border-white/10"
          />
          <button
            type="submit"
            disabled={!input.trim()}
            className={`p-3 rounded-full bg-gradient-to-br ${btnGradient} text-white shadow-lg hover:scale-105 active:scale-95 transition-all disabled:opacity-50 disabled:hover:scale-100 flex items-center justify-center`}
          >
            <FiSend size={20} />
          </button>
        </form>
      </div>
    </div>
  );
}
