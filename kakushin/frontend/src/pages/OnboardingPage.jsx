/** OnboardingPage — 5-step dynamic persona quiz. */

import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import useUserStore from '../stores/useUserStore';

const INCOME_TYPES = [
  { value: 'salary', emoji: '💼', label: 'Salary' },
  { value: 'gig', emoji: '🛵', label: 'Gig Work' },
  { value: 'business', emoji: '🏪', label: 'Business' },
  { value: 'freelance', emoji: '💻', label: 'Freelance' },
  { value: 'farming', emoji: '🌾', label: 'Farming' },
  { value: 'mixed', emoji: '🔀', label: 'Mixed' },
];

const INCOME_CONSISTENCY = [
  { value: 'steady_monthly', emoji: '📅', label: 'Steady Monthly' },
  { value: 'variable', emoji: '📊', label: 'Variable' },
  { value: 'seasonal', emoji: '🌦️', label: 'Seasonal' },
  { value: 'irregular', emoji: '🎲', label: 'Irregular' },
];

const GOALS = [
  { value: 'emergency_fund', emoji: '🏥', label: 'Emergency Fund' },
  { value: 'retirement', emoji: '🏖️', label: 'Retirement' },
  { value: 'education', emoji: '🎓', label: 'Education' },
  { value: 'home_purchase', emoji: '🏠', label: 'Home' },
  { value: 'wedding', emoji: '💒', label: 'Wedding' },
  { value: 'wealth_building', emoji: '📈', label: 'Wealth Building' },
  { value: 'debt_repayment', emoji: '💳', label: 'Debt Repayment' },
];

const INVESTMENT_HABITS = [
  { value: 'none', emoji: '🚫', label: "I don't invest" },
  { value: 'occasional', emoji: '🎯', label: 'Occasionally' },
  { value: 'regular_sip', emoji: '🔄', label: 'Regular SIP' },
  { value: 'active_trading', emoji: '📱', label: 'Active Trading' },
];

const RISK_OPTIONS = [
  { value: 'conservative', emoji: '🛡️', label: 'Play it Safe' },
  { value: 'moderate', emoji: '⚖️', label: 'Balanced' },
  { value: 'aggressive', emoji: '🚀', label: 'Go for Growth' },
];

const FIN_TOPICS = [
  { value: 'sip', label: 'SIP' },
  { value: 'mutual_funds', label: 'Mutual Funds' },
  { value: 'insurance', label: 'Insurance' },
  { value: 'fd', label: 'Fixed Deposits' },
  { value: 'stocks', label: 'Stocks' },
  { value: 'bonds', label: 'Bonds' },
  { value: 'ppf', label: 'PPF' },
  { value: 'nps', label: 'NPS' },
  { value: 'crypto', label: 'Crypto' },
  { value: 'tax_saving', label: 'Tax Saving' },
];

const LANGUAGES = [
  { value: 'english', emoji: '🇬🇧', label: 'English' },
  { value: 'hindi', emoji: '🇮🇳', label: 'हिंदी' },
  { value: 'marathi', emoji: '🏛️', label: 'मराठी' },
  { value: 'kannada', emoji: '🏛️', label: 'ಕನ್ನಡ' },
];

const THEMES = [
  { value: 'vehicle', emoji: '🚗', label: 'Vehicle', tiers: ['🚲', '🛵', '🏍️', '🚗', '🏎️'] },
  { value: 'plant', emoji: '🌳', label: 'Plant', tiers: ['🥀', '🌱', '🌿', '🌳', '🌸'] },
  { value: 'pet', emoji: '🐕', label: 'Pet', tiers: ['😿', '🐕', '🐕', '🐕‍🦺', '🦁'] },
  { value: 'home', emoji: '🏠', label: 'Home', tiers: ['🏚️', '⛺', '🏠', '🏡', '🏰'] },
];

export default function OnboardingPage() {
  const [step, setStep] = useState(0);
  const [formData, setFormData] = useState({
    income_type: '',
    income_consistency: '',
    future_goals: [],
    investment_habits: 'none',
    risk_appetite: 'moderate',
    fin_education_topics: [],
    language: 'english',
    avatar_theme: 'plant',
    accessibility_flags: { screen_reader: false, high_contrast: false, reduced_motion: false },
  });
  const [saving, setSaving] = useState(false);
  const navigate = useNavigate();
  const savePersona = useUserStore((s) => s.savePersona);

  const toggleGoal = (goal) => {
    setFormData((prev) => ({
      ...prev,
      future_goals: prev.future_goals.includes(goal)
        ? prev.future_goals.filter((g) => g !== goal)
        : [...prev.future_goals, goal],
    }));
  };

  const toggleTopic = (topic) => {
    setFormData((prev) => ({
      ...prev,
      fin_education_topics: prev.fin_education_topics.includes(topic)
        ? prev.fin_education_topics.filter((t) => t !== topic)
        : [...prev.fin_education_topics, topic],
    }));
  };

  const toggleAccessibility = (key) => {
    setFormData((prev) => ({
      ...prev,
      accessibility_flags: {
        ...prev.accessibility_flags,
        [key]: !prev.accessibility_flags[key],
      },
    }));
  };

  const canProceed = () => {
    switch (step) {
      case 0: return formData.income_type && formData.income_consistency;
      case 1: return formData.future_goals.length > 0;
      case 2: return true; // knowledge check is optional
      case 3: return formData.language && formData.avatar_theme;
      case 4: return true; // accessibility is optional
      default: return false;
    }
  };

  const handleComplete = async () => {
    setSaving(true);
    try {
      const payload = {
        ...formData,
        fin_education_score: formData.fin_education_topics.length,
      };
      await savePersona(payload);
      navigate('/garden');
    } catch (err) {
      alert('Failed to save profile: ' + err.message);
    } finally {
      setSaving(false);
    }
  };

  const TOTAL_STEPS = 5;

  return (
    <div className="page flex flex-col items-center justify-center" style={{ minHeight: '100vh' }}>
      <div className="wizard">
        {/* Progress dots */}
        <div className="wizard-progress">
          {Array.from({ length: TOTAL_STEPS }).map((_, i) => (
            <div
              key={i}
              className={`wizard-dot ${i === step ? 'active' : ''} ${i < step ? 'completed' : ''}`}
            />
          ))}
        </div>

        {/* Step 0: Income */}
        {step === 0 && (
          <div className="wizard-step">
            <h2 className="text-2xl font-bold mb-2">How do you earn?</h2>
            <p className="text-secondary text-sm mb-5">This helps us personalise your experience</p>

            <div className="option-grid mb-5">
              {INCOME_TYPES.map((opt) => (
                <div
                  key={opt.value}
                  className={`option-card ${formData.income_type === opt.value ? 'selected' : ''}`}
                  onClick={() => setFormData({ ...formData, income_type: opt.value })}
                >
                  <span className="option-emoji">{opt.emoji}</span>
                  <span className="option-label">{opt.label}</span>
                </div>
              ))}
            </div>

            <h3 className="text-lg font-semibold mb-3">How regular is your income?</h3>
            <div className="option-grid">
              {INCOME_CONSISTENCY.map((opt) => (
                <div
                  key={opt.value}
                  className={`option-card ${formData.income_consistency === opt.value ? 'selected' : ''}`}
                  onClick={() => setFormData({ ...formData, income_consistency: opt.value })}
                >
                  <span className="option-emoji">{opt.emoji}</span>
                  <span className="option-label">{opt.label}</span>
                </div>
              ))}
            </div>
          </div>
        )}

        {/* Step 1: Goals & Habits */}
        {step === 1 && (
          <div className="wizard-step">
            <h2 className="text-2xl font-bold mb-2">What are you saving for?</h2>
            <p className="text-secondary text-sm mb-5">Select all that apply</p>

            <div className="option-grid mb-5">
              {GOALS.map((opt) => (
                <div
                  key={opt.value}
                  className={`option-card ${formData.future_goals.includes(opt.value) ? 'selected' : ''}`}
                  onClick={() => toggleGoal(opt.value)}
                >
                  <span className="option-emoji">{opt.emoji}</span>
                  <span className="option-label">{opt.label}</span>
                </div>
              ))}
            </div>

            <h3 className="text-lg font-semibold mb-3">How do you currently invest?</h3>
            <div className="option-grid mb-5">
              {INVESTMENT_HABITS.map((opt) => (
                <div
                  key={opt.value}
                  className={`option-card ${formData.investment_habits === opt.value ? 'selected' : ''}`}
                  onClick={() => setFormData({ ...formData, investment_habits: opt.value })}
                >
                  <span className="option-emoji">{opt.emoji}</span>
                  <span className="option-label">{opt.label}</span>
                </div>
              ))}
            </div>

            <h3 className="text-lg font-semibold mb-3">Comfort with market ups and downs?</h3>
            <div className="option-grid">
              {RISK_OPTIONS.map((opt) => (
                <div
                  key={opt.value}
                  className={`option-card ${formData.risk_appetite === opt.value ? 'selected' : ''}`}
                  onClick={() => setFormData({ ...formData, risk_appetite: opt.value })}
                >
                  <span className="option-emoji">{opt.emoji}</span>
                  <span className="option-label">{opt.label}</span>
                </div>
              ))}
            </div>
          </div>
        )}

        {/* Step 2: Financial Knowledge */}
        {step === 2 && (
          <div className="wizard-step">
            <h2 className="text-2xl font-bold mb-2">Financial Knowledge</h2>
            <p className="text-secondary text-sm mb-5">
              Which of these do you know about? ({formData.fin_education_topics.length}/10)
            </p>

            <div className="checklist">
              {FIN_TOPICS.map((topic) => (
                <label
                  key={topic.value}
                  className={`checklist-item ${formData.fin_education_topics.includes(topic.value) ? 'checked' : ''}`}
                >
                  <input
                    type="checkbox"
                    checked={formData.fin_education_topics.includes(topic.value)}
                    onChange={() => toggleTopic(topic.value)}
                  />
                  <span>{topic.label}</span>
                </label>
              ))}
            </div>
          </div>
        )}

        {/* Step 3: Language & Avatar */}
        {step === 3 && (
          <div className="wizard-step">
            <h2 className="text-2xl font-bold mb-2">Language & Avatar</h2>
            <p className="text-secondary text-sm mb-5">Choose your language and Tamagotchi theme</p>

            <h3 className="text-lg font-semibold mb-3">Preferred Language</h3>
            <div className="option-grid mb-5">
              {LANGUAGES.map((opt) => (
                <div
                  key={opt.value}
                  className={`option-card ${formData.language === opt.value ? 'selected' : ''}`}
                  onClick={() => setFormData({ ...formData, language: opt.value })}
                >
                  <span className="option-emoji">{opt.emoji}</span>
                  <span className="option-label">{opt.label}</span>
                </div>
              ))}
            </div>

            <h3 className="text-lg font-semibold mb-3">Your Tamagotchi Theme</h3>
            <div className="option-grid">
              {THEMES.map((theme) => (
                <div
                  key={theme.value}
                  className={`option-card ${formData.avatar_theme === theme.value ? 'selected' : ''}`}
                  onClick={() => setFormData({ ...formData, avatar_theme: theme.value })}
                  style={{ padding: 'var(--space-3)' }}
                >
                  <span className="option-emoji">{theme.emoji}</span>
                  <span className="option-label">{theme.label}</span>
                  <div className="flex justify-center gap-1 mt-2" style={{ fontSize: 20 }}>
                    {theme.tiers.map((t, i) => (
                      <span key={i} title={`Tier ${i + 1}`} style={{ opacity: 0.5 + (i * 0.125) }}>{t}</span>
                    ))}
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}

        {/* Step 4: Accessibility */}
        {step === 4 && (
          <div className="wizard-step">
            <h2 className="text-2xl font-bold mb-2">Accessibility</h2>
            <p className="text-secondary text-sm mb-5">Optional settings for a comfortable experience</p>

            <div className="flex flex-col gap-4">
              {[
                { key: 'screen_reader', label: 'Screen Reader Mode', desc: 'Enhanced ARIA labels and announcements' },
                { key: 'high_contrast', label: 'High Contrast', desc: 'Increased text contrast for better readability' },
                { key: 'reduced_motion', label: 'Reduced Motion', desc: 'Minimise animations and transitions' },
              ].map(({ key, label, desc }) => (
                <div key={key} className="card-glass flex justify-between items-center">
                  <div>
                    <div className="font-semibold">{label}</div>
                    <div className="text-sm text-secondary">{desc}</div>
                  </div>
                  <label className="toggle">
                    <input
                      type="checkbox"
                      checked={formData.accessibility_flags[key]}
                      onChange={() => toggleAccessibility(key)}
                    />
                    <span className="toggle-slider" />
                  </label>
                </div>
              ))}
            </div>
          </div>
        )}

        {/* Navigation */}
        <div className="wizard-actions">
          {step > 0 && (
            <button className="btn btn-ghost" onClick={() => setStep(step - 1)}>
              ← Back
            </button>
          )}
          <div style={{ flex: 1 }} />
          {step < TOTAL_STEPS - 1 ? (
            <button
              className="btn btn-primary"
              disabled={!canProceed()}
              onClick={() => setStep(step + 1)}
            >
              Next →
            </button>
          ) : (
            <button
              className="btn btn-accent btn-lg"
              disabled={saving}
              onClick={handleComplete}
            >
              {saving ? '⏳ Saving...' : '🚀 Start Your Journey'}
            </button>
          )}
        </div>
      </div>
    </div>
  );
}
