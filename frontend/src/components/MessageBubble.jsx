export default function MessageBubble({ text, sender, emotion }) {
  const isUser = sender === 'user';

  // System bubbles adjust slightly based on the current emotion to blend in
  const systemBg = {
    Happy: 'bg-white/80 text-orange-900',
    'Super Excited': 'bg-white/90 text-orange-950 font-bold',
    Sad: 'bg-white/10 text-blue-50',
    Angry: 'bg-red-950/50 text-red-50',
    Stressed: 'bg-white/60 text-teal-900',
    Emotional: 'bg-white/80 text-purple-900',
    Neutral: 'bg-white/50 text-gray-900'
  }[emotion] || 'bg-white/50 text-gray-900';

  return (
    <div className={`flex ${isUser ? 'justify-end' : 'justify-start'} animate-in fade-in slide-in-from-bottom-2 duration-300`}>
      <div
        className={`max-w-[80%] px-5 py-3 rounded-2xl shadow-sm backdrop-blur-md border border-white/20
          ${isUser 
            ? 'bg-gradient-to-br from-indigo-500 to-purple-600 text-white rounded-tr-none' 
            : `${systemBg} rounded-tl-none`
          }
        `}
      >
        <p className="text-sm md:text-base leading-relaxed">{text}</p>
      </div>
    </div>
  );
}
