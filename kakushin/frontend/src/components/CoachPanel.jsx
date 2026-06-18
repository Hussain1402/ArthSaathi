/** CoachPanel — dual-mode AI coaching slide-up panel. */

import { useState } from 'react';
import useCoachStore from '../stores/useCoachStore';

const ARENA_SUGGESTIONS = [
  "What does this shock card mean?",
  "Should I put more in safety?",
  "What would a smart investor do here?",
];

const GARDEN_SUGGESTIONS = [
  "How do I diversify my portfolio?",
  "Why is my avatar declining?",
  "What is an SIP and should I start one?",
];

export default function CoachPanel() {
  const {
    isOpen, close, messages, isLoading,
    currentScreen, sendMessage, clearMessages,
  } = useCoachStore();
  const [input, setInput] = useState('');

  const suggestions = currentScreen === 'arena' ? ARENA_SUGGESTIONS : GARDEN_SUGGESTIONS;
  const modeLabel = currentScreen === 'arena' ? '🎮 Game Coach' : '📊 Portfolio Advisor';
  const modeLabelClass = currentScreen === 'arena' ? 'coach-mode-label--arena' : 'coach-mode-label--garden';

  const handleSend = async (text) => {
    const query = text || input.trim();
    if (!query) return;
    setInput('');
    await sendMessage(query);
  };

  if (!isOpen) return null;

  return (
    <>
      <div className="panel-overlay active" onClick={close} />
      <div className="panel active" style={{ maxHeight: '80vh' }}>
        <div className="panel-handle" />

        {/* Header */}
        <div className="flex justify-between items-center mb-4">
          <div className="flex items-center gap-3">
            <span style={{ fontSize: 28 }}>🤖</span>
            <div>
              <h3 className="font-semibold">Coach's Timeout</h3>
              <span className={`coach-mode-label ${modeLabelClass}`}>{modeLabel}</span>
            </div>
          </div>
          <button className="btn btn-ghost btn-sm" onClick={close}>✕</button>
        </div>

        {/* Messages */}
        <div
          className="flex flex-col gap-2 mb-4"
          style={{ maxHeight: '40vh', overflowY: 'auto', paddingRight: 'var(--space-2)' }}
        >
          {messages.length === 0 && (
            <div className="text-center" style={{ padding: 'var(--space-6) 0' }}>
              <p className="text-secondary text-sm">
                {currentScreen === 'arena'
                  ? "Ask me about the shock card or your strategy!"
                  : "Ask me about your portfolio or financial concepts!"}
              </p>
            </div>
          )}

          {messages.map((msg, i) => (
            <div
              key={i}
              className={`coach-message ${msg.role === 'user' ? 'coach-message--user' : 'coach-message--coach'}`}
            >
              <p className="text-sm">{msg.text}</p>
              {msg.cached && (
                <span className="text-xs text-muted mt-1" style={{ display: 'block' }}>⚡ Cached response</span>
              )}
            </div>
          ))}

          {isLoading && (
            <div className="coach-message coach-message--coach">
              <p className="text-sm text-muted">Coach is thinking...</p>
            </div>
          )}
        </div>

        {/* Suggestions */}
        {messages.length === 0 && (
          <div className="flex flex-wrap gap-2 mb-3">
            {suggestions.map((s, i) => (
              <button
                key={i}
                className="btn btn-ghost btn-sm"
                onClick={() => handleSend(s)}
                style={{ fontSize: 'var(--font-size-xs)' }}
              >
                {s}
              </button>
            ))}
          </div>
        )}

        {/* Input */}
        <div className="flex gap-2">
          <input
            className="input"
            placeholder="Ask the coach..."
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={(e) => e.key === 'Enter' && handleSend()}
            disabled={isLoading}
          />
          <button
            className="btn btn-primary"
            onClick={() => handleSend()}
            disabled={!input.trim() || isLoading}
          >
            →
          </button>
        </div>
      </div>
    </>
  );
}
