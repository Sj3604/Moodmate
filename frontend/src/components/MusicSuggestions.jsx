import { FiMusic, FiExternalLink } from 'react-icons/fi';

export default function MusicSuggestions({ suggestions, emotion }) {
  if (!suggestions) return null;

  const getThemeColors = () => {
    switch(emotion) {
      case 'Happy': return 'bg-yellow-100/50 border-yellow-200 text-yellow-900';
      case 'Sad': return 'bg-blue-900/50 border-blue-800 text-blue-100';
      case 'Angry': return 'bg-red-900/50 border-red-800 text-red-100';
      case 'Stressed': return 'bg-teal-900/50 border-teal-800 text-teal-100';
      default: return 'bg-gray-200/50 border-gray-300 text-gray-800';
    }
  };

  return (
    <div className={`p-6 rounded-3xl border backdrop-blur-md shadow-xl transition-colors duration-500 ${getThemeColors()}`}>
      <div className="flex items-center gap-3 mb-4 border-b border-current/20 pb-4">
        <div className="p-3 rounded-full bg-current/10">
          <FiMusic size={24} />
        </div>
        <h2 className="text-xl font-bold tracking-tight">Smart Suggestions</h2>
      </div>
      
      <div className="space-y-4">
        <div>
          <h3 className="text-sm uppercase tracking-wider font-semibold opacity-70 mb-2">Activities</h3>
          <p className="font-medium leading-relaxed bg-current/5 p-4 rounded-2xl">{suggestions.text}</p>
        </div>
        
        {suggestions.url && (
          <div className="pt-2">
            <h3 className="text-sm uppercase tracking-wider font-semibold opacity-70 mb-2">Recommended Playlist</h3>
            <a 
              href={suggestions.url} 
              target="_blank" 
              rel="noopener noreferrer"
              className="flex items-center justify-between p-4 rounded-2xl bg-black/10 dark:bg-white/10 hover:bg-black/20 dark:hover:bg-white/20 transition-all group"
            >
              <div className="font-semibold text-lg">{suggestions.music_label}</div>
              <FiExternalLink className="group-hover:scale-125 transition-transform" />
            </a>
          </div>
        )}
      </div>
    </div>
  );
}
