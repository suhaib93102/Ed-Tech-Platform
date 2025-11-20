import React, { useState } from 'react';
import './App.css';
import ImageUpload from './components/ImageUpload';
import TextInput from './components/TextInput';
import Results from './components/Results';
import { solveQuestion } from './services/api';
import { FiGrid, FiHelpCircle, FiBook, FiUser, FiLogOut } from 'react-icons/fi';
import { MdAddCircleOutline } from 'react-icons/md';

function App() {
  const [mode, setMode] = useState('image'); // 'image' or 'text'
  const [loading, setLoading] = useState(false);
  const [results, setResults] = useState(null);
  const [error, setError] = useState(null);
  const [currentPage, setCurrentPage] = useState('ask'); // 'dashboard', 'questions', 'ask', 'subjects', 'profile'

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
      {/* Sidebar Navigation */}
      <aside className="sidebar">
        <div className="user-profile">
          <div className="avatar">
            <img src="https://ui-avatars.com/api/?name=Alex+Johnson&background=3b82f6&color=fff" alt="Alex Johnson" />
          </div>
          <h3>Alex Johnson</h3>
          <p>Student</p>
        </div>

        <nav className="nav-menu">
          <button 
            className={currentPage === 'dashboard' ? 'active' : ''}
            onClick={() => setCurrentPage('dashboard')}
          >
            <FiGrid /> Dashboard
          </button>
          <button 
            className={currentPage === 'questions' ? 'active' : ''}
            onClick={() => setCurrentPage('questions')}
          >
            <FiHelpCircle /> My Questions
          </button>
          <button 
            className={currentPage === 'ask' ? 'active' : ''}
            onClick={() => setCurrentPage('ask')}
          >
            <MdAddCircleOutline /> Ask a Question
          </button>
          <button 
            className={currentPage === 'subjects' ? 'active' : ''}
            onClick={() => setCurrentPage('subjects')}
          >
            <FiBook /> Subjects
          </button>
          <button 
            className={currentPage === 'profile' ? 'active' : ''}
            onClick={() => setCurrentPage('profile')}
          >
            <FiUser /> Profile
          </button>
        </nav>

        <button className="upgrade-btn">
          ⭐ Upgrade Plan
        </button>
      </aside>

      {/* Main Content */}
      <main className="main-content">
        <header className="page-header">
          <h1>Add a New Question</h1>
          <p>Choose how you'd like to submit your question</p>
        </header>

        <div className="mode-tabs">
          <button
            className={mode === 'image' ? 'tab active' : 'tab'}
            onClick={() => setMode('image')}
          >
            📷 Image Upload
          </button>
          <button
            className={mode === 'text' ? 'tab active' : 'tab'}
            onClick={() => setMode('text')}
          >
            ✍️ Text Input
          </button>
        </div>

        <div className="input-section">
          {mode === 'image' ? (
            <ImageUpload onSubmit={handleSubmit} loading={loading} />
          ) : (
            <TextInput onSubmit={handleSubmit} loading={loading} />
          )}
        </div>

        {loading && (
          <div className="loading-overlay">
            <div className="loading-card">
              <div className="spinner-dual">
                <div className="spinner-ring"></div>
                <div className="spinner-ring"></div>
              </div>
              <div className="progress-bar">
                <div className="progress-fill"></div>
              </div>
              <p>Processing your question...</p>
              <div className="loading-dots">
                <span></span>
                <span></span>
                <span></span>
              </div>
            </div>
          </div>
        )}

        {error && (
          <div className="error-card">
            <div className="error-icon">⚠️</div>
            <h3>Oops! Something went wrong</h3>
            <p>{error}</p>
          </div>
        )}

        {results && <Results data={results} />}
      </main>
    </div>
  );
}

export default App;
