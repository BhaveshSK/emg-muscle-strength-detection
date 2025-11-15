import React, { useState } from 'react';
import AnalysisPage from './AnalysisPage';
import './App.css';

function App() {
  const [started, setStarted] = useState(false);

  return (
    <div className="App">
      {!started ? (
        <div className="welcome-page">
          <div className="welcome-container">
            <div className="header">
              <h1 className="main-title">EMG-Based Muscle Strength Detection</h1>
              <p className="subtitle">
                Advanced electromyography analysis using machine learning
              </p>
            </div>
            
            <div className="features">
              <div className="feature-card">
                <h3>🔬 Real-time Analysis</h3>
                <p>Analyze muscle electrical activity in real-time</p>
              </div>
              <div className="feature-card">
                <h3>🧠 AI Classification</h3>
                <p>Machine learning powered strength assessment</p>
              </div>
              <div className="feature-card">
                <h3>📋 Medical Report</h3>
                <p>Generate professional medical recommendations</p>
              </div>
            </div>
            
            <div className="instructions">
              <h3>Before Starting:</h3>
              <ul>
                <li>Ensure Arduino is connected and EMG sensor is attached</li>
                <li>Place electrodes on the target muscle</li>
                <li>Make sure the Flask server is running</li>
              </ul>
            </div>
            
            <button 
              className="start-button"
              onClick={() => setStarted(true)}
            >
              Start Analysis
            </button>
            
            <div className="footer">
              <p>⚠️ This system is for educational purposes. Consult healthcare professionals for medical advice.</p>
            </div>
          </div>
        </div>
      ) : (
        <AnalysisPage onBack={() => setStarted(false)} />
      )}
    </div>
  );
}

export default App;