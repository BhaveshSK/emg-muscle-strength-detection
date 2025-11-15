import React, { useState } from 'react';
import axios from 'axios';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend,
} from 'chart.js';
import { Line } from 'react-chartjs-2';

// Register Chart.js components
ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend
);

function AnalysisPage({ onBack }) {
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const analyzeEMG = async () => {
    setLoading(true);
    setError(null);
    setResult(null);

    try {
      const response = await axios.post('/analyze');
      setResult(response.data);
    } catch (err) {
      setError(err.response?.data?.message || 'Analysis failed. Please check Arduino connection.');
    } finally {
      setLoading(false);
    }
  };

  const downloadPrescription = async () => {
    try {
      const response = await axios.post('/download_prescription', result, {
        responseType: 'blob'
      });
      
      const blob = new Blob([response.data], { type: 'text/plain' });
      const url = window.URL.createObjectURL(blob);
      const link = document.createElement('a');
      link.href = url;
      link.download = `EMG_Prescription_${new Date().getTime()}.txt`;
      document.body.appendChild(link);
      link.click();
      link.remove();
      window.URL.revokeObjectURL(url);
    } catch (err) {
      alert('Failed to download prescription');
    }
  };

  const getStrengthColor = (strength) => {
    switch (strength?.toLowerCase()) {
      case 'strong': return '#4CAF50';
      case 'mild': return '#FF9800';
      case 'weak': return '#F44336';
      default: return '#757575';
    }
  };

  const getStrengthIcon = (strength) => {
    switch (strength?.toLowerCase()) {
      case 'strong': return '💪';
      case 'mild': return '👍';
      case 'weak': return '⚠️';
      default: return '❓';
    }
  };

  // Prepare chart data
  const chartData = result ? {
    labels: result.signal.map((_, index) => (index / 200).toFixed(2)), // Time in seconds
    datasets: [
      {
        label: 'EMG Signal',
        data: result.signal,
        borderColor: '#DC143C', // Crimson red to match reference
        backgroundColor: 'rgba(220, 20, 60, 0.1)',
        borderWidth: 1.5,
        tension: 0.1,
        pointRadius: 0, // Hide points for cleaner look
        pointHoverRadius: 3,
      },
    ],
  } : null;

  const chartOptions = {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: {
        display: false, // Hide legend for cleaner look
      },
      title: {
        display: true,
        text: 'Interactive EMG Signal View',
        font: {
          size: 14,
          weight: 'bold'
        }
      },
    },
    scales: {
      x: {
        display: true,
        title: {
          display: true,
          text: 'Time (seconds)',
          font: {
            size: 12,
            weight: 'bold'
          }
        },
        grid: {
          color: 'rgba(0, 0, 0, 0.1)',
        }
      },
      y: {
        display: true,
        title: {
          display: true,
          text: 'EMG Value',
          font: {
            size: 12,
            weight: 'bold'
          }
        },
        grid: {
          color: 'rgba(0, 0, 0, 0.1)',
        }
      },
    },
    elements: {
      line: {
        borderColor: '#DC143C',
        backgroundColor: 'rgba(220, 20, 60, 0.1)',
      }
    },
    interaction: {
      intersect: false,
      mode: 'index',
    },
  };

  return (
    <div className="analysis-page">
      <div className="analysis-header">
        <button className="back-button" onClick={onBack}>
          ← Back to Home
        </button>
        <h2>EMG Signal Analysis</h2>
      </div>

      {!result && !loading && (
        <div className="analysis-start">
          <div className="analysis-instructions">
            <h3>Ready for Analysis</h3>
            <p>Make sure:</p>
            <ul>
              <li>EMG electrodes are properly placed on the muscle</li>
              <li>Arduino is connected and running</li>
              <li>Patient is ready for muscle contraction</li>
            </ul>
          </div>
          <button 
            className="analyze-button"
            onClick={analyzeEMG}
            disabled={loading}
          >
            Analyze Muscle Strength
          </button>
        </div>
      )}

      {loading && (
        <div className="loading">
          <div className="loading-spinner"></div>
          <h3>Analyzing EMG Signal...</h3>
          <p>Please wait while we collect and process the muscle data.</p>
          <p>Duration: 3 seconds</p>
        </div>
      )}

      {error && (
        <div className="error">
          <h3>⚠️ Analysis Error</h3>
          <p>{error}</p>
          <button onClick={analyzeEMG} className="retry-button">
            Try Again
          </button>
        </div>
      )}

      {result && (
        <div className="results">
          <div className="results-header">
            <h3>Analysis Complete</h3>
            <p className="timestamp">Analysis performed on: {result.timestamp}</p>
          </div>

          <div className="results-grid">
            {/* Muscle Strength Classification */}
            <div className="result-card strength-card">
              <h4>Muscle Strength Classification</h4>
              <div 
                className="strength-result"
                style={{ color: getStrengthColor(result.strength) }}
              >
                <span className="strength-icon">
                  {getStrengthIcon(result.strength)}
                </span>
                <span className="strength-text">
                  {result.strength?.toUpperCase()}
                </span>
              </div>
              <div className="confidence-scores">
                <h5>Confidence Scores:</h5>
                {result.confidence && Object.entries(result.confidence).map(([key, value]) => (
                  <div key={key} className="confidence-item">
                    <span>{key}: </span>
                    <span>{(value * 100).toFixed(1)}%</span>
                  </div>
                ))}
              </div>
            </div>

            {/* Features */}
            <div className="result-card features-card">
              <h4>Extracted Features</h4>
              <div className="features-list">
                <div className="feature-item">
                  <label>RMS (Root Mean Square):</label>
                  <span>{result.features.rms.toFixed(2)}</span>
                </div>
                <div className="feature-item">
                  <label>MAV (Mean Absolute Value):</label>
                  <span>{result.features.mav.toFixed(2)}</span>
                </div>
                <div className="feature-item">
                  <label>Wavelength:</label>
                  <span>{result.features.wavelength.toFixed(2)}</span>
                </div>
                <div className="feature-item">
                  <label>Dominant Frequency:</label>
                  <span>{result.features.dominant_frequency.toFixed(2)} Hz</span>
                </div>
              </div>
            </div>

            {/* Signal Chart */}
            <div className="result-card chart-card">
              <h4>EMG Signal Analysis</h4>
              {result.signal_plot && (
                <div className="signal-plot-container">
                  <img 
                    src={`data:image/png;base64,${result.signal_plot}`}
                    alt="EMG Signal Analysis"
                    className="emg-signal-image"
                  />
                </div>
              )}
              {chartData && (
                <div className="interactive-chart">
                  <h5>Interactive Signal View</h5>
                  <Line data={chartData} options={chartOptions} />
                </div>
              )}
              <div className="signal-info">
                <p>📊 Samples collected: {result.sample_count}</p>
                <p>⏱️ Duration: {result.duration_seconds} seconds</p>
                <p>📈 Sample rate: 200 Hz</p>
              </div>
            </div>

            {/* Medical Prescription */}
            <div className="result-card prescription-card">
              <h4>Medical Assessment & Recommendations</h4>
              
              <div className="diagnosis">
                <h5>📋 Diagnosis:</h5>
                <p>{result.prescription.diagnosis}</p>
              </div>

              <div className="recommendations">
                <h5>💡 Recommendations:</h5>
                <ul>
                  {result.prescription.recommendations.map((rec, index) => (
                    <li key={index}>{rec}</li>
                  ))}
                </ul>
              </div>

              <div className="precautions">
                <h5>⚠️ Precautions:</h5>
                <ul>
                  {result.prescription.precautions.map((prec, index) => (
                    <li key={index}>{prec}</li>
                  ))}
                </ul>
              </div>

              <button 
                className="download-button"
                onClick={downloadPrescription}
              >
                📥 Download Prescription
              </button>
            </div>
          </div>

          <div className="actions">
            <button 
              className="new-analysis-button"
              onClick={analyzeEMG}
            >
              Run New Analysis
            </button>
          </div>
        </div>
      )}
    </div>
  );
}

export default AnalysisPage;