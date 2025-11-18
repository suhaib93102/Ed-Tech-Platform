import React, { useState } from 'react';
import './App.css';
import ImageUpload from './components/ImageUpload';
import TextInput from './components/TextInput';
import Results from './components/Results';
import { solveQuestion } from './services/api';

function App() {
  const [mode, setMode] = useState('image'); // 'image' or 'text'
  const [loading, setLoading] = useState(false);
  const [results, setResults] = useState(null);
  const [error, setError] = useState(null);

  const handleSubmit = async (data) => {
    setLoading(true);
    setError(null);
    setResults(null);

    try {
      const response = await solveQuestion(data);
      setResults(response.data);
    } catch (err) {
      setError(err.response?.data?.error || 'An error occurred. Please try again.');
      console.error('Error:', err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="App">
      <header className="app-header">
        <h1>🎓 ED Tech Question Solver</h1>
        <p>Upload an image or type your question to get instant solutions</p>
      </header>

      <div className="mode-selector">
        <button
          className={mode === 'image' ? 'active' : ''}
          onClick={() => setMode('image')}
        >
          📷 Image Upload
        </button>
        <button
          className={mode === 'text' ? 'active' : ''}
          onClick={() => setMode('text')}
        >
          ⌨️ Text Input
        </button>
      </div>

      <div className="input-container">
        {mode === 'image' ? (
          <ImageUpload onSubmit={handleSubmit} loading={loading} />
        ) : (
          <TextInput onSubmit={handleSubmit} loading={loading} />
        )}
      </div>

      {loading && (
        <div className="loading">
          <div className="spinner"></div>
          <p>Processing your question...</p>
        </div>
      )}

      {error && (
        <div className="error-message">
          <h3>❌ Error</h3>
          <p>{error}</p>
        </div>
      )}

      {results && <Results data={results} />}
    </div>
  );
}

export default App;
