import { FiSmile, FiFrown, FiMeh, FiZap, FiHeart } from 'react-icons/fi';
import { BsLightningFill, BsDropletFill } from 'react-icons/bs';

export default function EmotionIndicator({ emotion }) {
  const emotionConfig = {
    Happy: { icon: FiSmile, label: 'Happy', color: 'text-yellow-500 bg-yellow-100' },
    'Super Excited': { icon: FiZap, label: 'Super Excited', color: 'text-orange-600 bg-orange-100 border border-orange-200' },
    Sad: { icon: FiFrown, label: 'Sad', color: 'text-blue-500 bg-blue-900/40 border border-blue-500/30' },
    Angry: { icon: BsLightningFill, label: 'Angry', color: 'text-red-500 bg-red-900/50 border border-red-500/30' },
    Stressed: { icon: BsDropletFill, label: 'Stressed', color: 'text-teal-600 bg-teal-100' },
    Emotional: { icon: FiHeart, label: 'Emotional', color: 'text-purple-600 bg-purple-100 border border-purple-200' },
    Neutral: { icon: FiMeh, label: 'Neutral', color: 'text-gray-500 bg-gray-200' }
  };

  const config = emotionConfig[emotion] || emotionConfig.Neutral;
  const Icon = config.icon;

  return (
    <div className="flex flex-col items-end">
      <div className={`flex items-center gap-2 px-4 py-2 rounded-full transition-all duration-500 ${config.color} shadow-lg`}>
        <Icon size={20} className="animate-pulse" />
        <span className="font-semibold text-sm tracking-wide">{config.label}</span>
      </div>
      <span className="text-xs opacity-60 mt-2 font-medium">Current Mood</span>
    </div>
  );
}
