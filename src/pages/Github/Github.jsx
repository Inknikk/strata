import { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { getQuizBank } from '../../firebase/firestore';
import { ChevronLeft, Layers, ArrowRight, Loader, BookOpen } from 'lucide-react';
import './Github.css';

export default function Github() {
  const navigate = useNavigate();
  const [bank, setBank] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    getQuizBank('GITHUB_BANKS').then(b => {
      setBank(b);
      setLoading(false);
    }).catch(() => setLoading(false));
  }, []);

  const sets = bank?.sets || [];
  const totalQuestions = bank?.questionCount || 0;

  function startSet(set) {
    navigate('/quiz/rapid', {
      state: {
        rapidQuestions: set.questions,
        quizTitle: `GitHub Banks — ${set.title}`,
      },
    });
  }

  if (loading) {
    return (
      <div className="gh-loading">
        <Loader size={24} className="gh-spinner"/> Loading questions…
      </div>
    );
  }

  return (
    <div className="gh-page">
      <div className="gh-bg"/>
      <div className="gh-container">
        <div className="gh-topbar glass">
          <button className="icon-btn" onClick={() => navigate('/')}><ChevronLeft size={20}/></button>
          <h2>GitHub Banks</h2>
          <div className="icon-btn-placeholder"/>
        </div>

        <div className="gh-hero">
          <div className="gh-hero-icon"><BookOpen size={32}/></div>
          <h1 className="gh-hero-title">GitHub Practice Banks</h1>
          <p className="gh-hero-sub">
            {totalQuestions} total questions · {sets.length} sets · ~{Math.floor(totalQuestions * 67 / 60)} min
          </p>
        </div>

        <div className="gh-grid">
          {sets.map((set, i) => (
            <div key={set.title} className="gh-set-card" onClick={() => startSet(set)}>
              <div className="gh-set-top">
                <Layers size={16} className="gh-set-icon"/>
                <span className="gh-set-label">Set {String(i + 1).padStart(2, '0')}</span>
              </div>
              <div className="gh-set-name">{set.title}</div>
              <div className="gh-set-meta">{set.questionCount} questions</div>
              <button className="gh-set-btn">
                Start <ArrowRight size={12} className="btn-arrow"/>
              </button>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
