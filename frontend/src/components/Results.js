import React from 'react';
import './Results.css';

const Results = ({ data }) => {
  if (!data || !data.success) return null;

  const { extracted_text, query, confidence, search_results, youtube_videos, metadata } = data;

  return (
    <div className="results">
      <h2>✅ Results</h2>
      
      {/* Processing Time */}
      {metadata && metadata.processing_time && (
        <div className="section processing-time">
          <div className="time-display">
            <span className="time-icon">⚡</span>
            <span className="time-text">
              Processed in {metadata.processing_time.toFixed(2)} seconds
            </span>
            <span className={`speed-badge ${metadata.processing_time <= 5 ? 'fast' : 'slow'}`}>
              {metadata.processing_time <= 5 ? '🚀 Fast' : '🐌 Slow'}
            </span>
          </div>
        </div>
      )}

      {/* Question Info */}
      {(extracted_text || query) && (
        <div className="section question-info">
          <h3>📝 Question</h3>
          <div className="question-text">
            {extracted_text ? (
              <>
                <p><strong>Extracted:</strong> {extracted_text.cleaned || extracted_text.original}</p>
                {extracted_text.translated && (
                  <p><strong>Translated:</strong> {extracted_text.translated}</p>
                )}
                <p className="meta">Language: {extracted_text.language || 'unknown'}</p>
              </>
            ) : (
              <>
                <p><strong>Query:</strong> {query.cleaned || query.original}</p>
                {query.translated && <p><strong>Translated:</strong> {query.translated}</p>}
              </>
            )}
          </div>
        </div>
      )}

      {/* Confidence Score */}
      {confidence && (
        <div className="section confidence-section">
          <h3>📊 Confidence Score</h3>
          <div className="confidence-bar">
            <div
              className={`confidence-fill grade-${confidence.grade?.toLowerCase()}`}
              style={{ width: `${confidence.overall_confidence}%` }}
            >
              {confidence.overall_confidence.toFixed(1)}%
            </div>
          </div>
          <div className="confidence-details">
            <span className={`badge ${confidence.reliability}`}>
              {confidence.reliability?.replace('_', ' ').toUpperCase()}
            </span>
            <span className="grade">Grade: {confidence.grade}</span>
          </div>
        </div>
      )}

      {/* Search Results */}
      {search_results && search_results.results && search_results.results.length > 0 && (
        <div className="section search-results">
          <h3>🔗 Top Solutions ({search_results.trusted_count} trusted sources)</h3>
          <div className="results-list">
            {search_results.results.slice(0, 5).map((result, index) => (
              <div key={index} className={`result-item ${result.is_trusted ? 'trusted' : ''}`}>
                <div className="result-header">
                  <h4>{result.title}</h4>
                  {result.is_trusted && <span className="trust-badge">✓ Trusted</span>}
                </div>
                <p className="snippet">{result.snippet}</p>
                <div className="result-footer">
                  <span className="domain">{result.domain}</span>
                  <a href={result.url} target="_blank" rel="noopener noreferrer">
                    Visit →
                  </a>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* YouTube Videos */}
      {youtube_videos && youtube_videos.length > 0 && (
        <div className="section youtube-section">
          <h3>🎥 Concept Explanation Videos</h3>
          <div className="video-grid">
            {youtube_videos.map((video, index) => (
              <div key={index} className="video-card">
                <div className="video-thumbnail">
                  <img src={video.thumbnail} alt={video.title} />
                  <a
                    href={video.url}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="play-button"
                  >
                    ▶️
                  </a>
                </div>
                <div className="video-info">
                  <h4>{video.title}</h4>
                  <p className="channel">{video.channel_title}</p>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
};

export default Results;
