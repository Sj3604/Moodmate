import { LineChart, Line, XAxis, YAxis, Tooltip, ResponsiveContainer } from 'recharts';
import { useMemo } from 'react';

export default function EmotionHistoryChart({ history }) {
  const chartData = useMemo(() => {
    // Map emotions to a numeric value for charting
    const emotionValues = {
      'Super Excited': 6,
      Happy: 5,
      Neutral: 3,
      Emotional: 2.5,
      Stressed: 2,
      Sad: 1,
      Angry: 0
    };
    
    return history.map((h, i) => ({
      name: `Msg ${i + 1}`,
      val: emotionValues[h.emotion] !== undefined ? emotionValues[h.emotion] : 3,
      label: h.emotion
    }));
  }, [history]);

  if (!history || history.length < 2) {
    return (
      <div className="p-6 mt-4 rounded-3xl border border-current/20 backdrop-blur-md shadow-xl bg-current/5 opacity-50">
        <p className="text-center text-sm font-medium">Send a few messages to see your mood history graph.</p>
      </div>
    );
  }

  return (
    <div className="p-6 mt-4 rounded-3xl border border-current/20 backdrop-blur-md shadow-xl bg-current/5 transition-all">
      <h3 className="text-sm uppercase tracking-wider font-semibold opacity-70 mb-4">Mood Over Time</h3>
      <div className="h-40 w-full">
        <ResponsiveContainer width="100%" height="100%">
          <LineChart data={chartData}>
            <XAxis dataKey="name" stroke="currentColor" strokeOpacity={0.5} tick={{fontSize: 12}} />
            <YAxis hide domain={[0, 5]} />
            <Tooltip 
              contentStyle={{ backgroundColor: '#1e293b', border: 'none', borderRadius: '1rem', color: '#fff' }}
              labelStyle={{ display: 'none' }}
              formatter={(value, name, props) => [props.payload.label, "Emotion"]}
            />
            <Line type="monotone" dataKey="val" stroke="currentColor" strokeWidth={3} dot={{ r: 4, strokeWidth: 2 }} activeDot={{ r: 6 }} />
          </LineChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
}
