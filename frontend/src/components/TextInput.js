import React, { useState } from 'react';
import './TextInput.css';

const TextInput = ({ onSubmit, loading }) => {
  const [text, setText] = useState('');

  const handleSubmit = (e) => {
    e.preventDefault();
    if (text.trim()) {
      onSubmit({ text: text.trim() });
    }
  };

  return (
    <div className="text-input">
      <h2>Type Your Question</h2>
      <form onSubmit={handleSubmit}>
        <textarea
          value={text}
          onChange={(e) => setText(e.target.value)}
          placeholder="Enter your question here... (supports Hindi, English, and other languages)"
          rows="6"
          disabled={loading}
        />
        <button
          type="submit"
          disabled={loading || !text.trim()}
          className="btn-submit"
        >
          {loading ? '⏳ Processing...' : '🔍 Solve Question'}
        </button>
      </form>
    </div>
  );
};

export default TextInput;
