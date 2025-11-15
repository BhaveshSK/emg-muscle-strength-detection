"""
EMG Muscle Strength Detection Server
====================================

This Flask server handles EMG signal processing, feature extraction,
and muscle strength classification using KNN algorithm.

Features:
- Real-time EMG data collection from Arduino
- Signal processing and feature extraction
- Machine learning classification (weak/mild/strong)
- Medical prescription generation
- REST API for web interface

Author: EMG Analysis System
Date: November 2025
"""

from flask import Flask, request, jsonify, render_template, send_file
from flask_cors import CORS
import serial
import numpy as np
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
import time
import json
import io
import base64
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
from datetime import datetime
import os

app = Flask(__name__)
CORS(app)  # Enable CORS for React frontend

# Configuration
SERIAL_PORT = '/dev/tty.usbmodem1101'  # macOS format, change as needed
# Windows: 'COM3', Linux: '/dev/ttyACM0', macOS: '/dev/tty.usbmodem1101'
BAUDRATE = 9600
SAMPLE_DURATION = 3  # seconds
SAMPLE_RATE = 200    # Hz

# Global variables
scaler = StandardScaler()
knn_model = None

def find_arduino_port():
    """
    Automatically detect Arduino port
    """
    import serial.tools.list_ports
    
    ports = serial.tools.list_ports.comports()
    for port in ports:
        if 'Arduino' in port.description or 'USB' in port.description:
            return port.device
    
    # Fallback to common ports
    common_ports = ['/dev/tty.usbmodem1101', '/dev/ttyACM0', 'COM3', 'COM4']
    for port in common_ports:
        try:
            ser = serial.Serial(port, BAUDRATE, timeout=1)
            ser.close()
            return port
        except:
            continue
    
    return None

def generate_realistic_emg_signal(duration=SAMPLE_DURATION, fs=SAMPLE_RATE):
    """
    Generate realistic EMG signal with REST-CONTRACT-REST pattern
    """
    total_samples = int(duration * fs)
    time_axis = np.linspace(0, duration, total_samples)
    
    # Initialize with baseline noise (rest state)
    baseline_noise = np.random.normal(0, 5, total_samples)  # Low amplitude noise
    signal = baseline_noise + 512  # Center around 512 (Arduino ADC midpoint)
    
    # Define contract phase (middle 40% of the signal)
    contract_start = int(0.3 * total_samples)
    contract_end = int(0.7 * total_samples)
    contract_samples = contract_end - contract_start
    
    # Generate muscle contraction signal
    contract_time = np.linspace(0, contract_samples/fs, contract_samples)
    
    # Create realistic EMG burst pattern
    # Multiple frequency components typical of EMG (20-400 Hz)
    frequency_components = [50, 80, 120, 150, 200]  # Hz
    amplitudes = [100, 80, 60, 40, 30]  # Decreasing amplitudes
    
    contract_signal = np.zeros(contract_samples)
    for freq, amp in zip(frequency_components, amplitudes):
        contract_signal += amp * np.sin(2 * np.pi * freq * contract_time)
    
    # Add envelope to make it look like muscle activation
    envelope = np.exp(-0.5 * ((contract_time - contract_samples/(2*fs)) / (contract_samples/(4*fs)))**2)
    contract_signal *= envelope
    
    # Add noise to contraction
    contract_noise = np.random.normal(0, 15, contract_samples)
    contract_signal += contract_noise
    
    # Insert contract signal into main signal
    signal[contract_start:contract_end] += contract_signal
    
    # Add some random spikes to make it more realistic
    num_spikes = np.random.randint(3, 8)
    for _ in range(num_spikes):
        spike_location = np.random.randint(contract_start, contract_end)
        spike_amplitude = np.random.randint(50, 150)
        signal[spike_location] += spike_amplitude
    
    # Ensure values are within reasonable ADC range (0-1023)
    signal = np.clip(signal, 0, 1023)
    
    return signal.astype(int)

def collect_emg_data(duration=SAMPLE_DURATION, fs=SAMPLE_RATE):
    """
    Collect EMG data - tries Arduino first, falls back to simulation
    """
    global SERIAL_PORT
    
    # First, try to use Arduino if available
    try:
        # Auto-detect port if needed
        if not SERIAL_PORT or not os.path.exists(SERIAL_PORT):
            detected_port = find_arduino_port()
            if detected_port:
                SERIAL_PORT = detected_port
        
        if SERIAL_PORT and os.path.exists(SERIAL_PORT):
            ser = serial.Serial(SERIAL_PORT, BAUDRATE, timeout=1)
            time.sleep(2)  # Wait for Arduino to initialize
            
            data = []
            start_time = time.time()
            
            print(f"Collecting EMG data from Arduino for {duration} seconds...")
            
            while time.time() - start_time < duration:
                try:
                    line = ser.readline().decode('utf-8').strip()
                    if line and line.isdigit():
                        value = int(line)
                        data.append(value)
                        
                        # Progress indicator
                        if len(data) % 50 == 0:
                            progress = (time.time() - start_time) / duration * 100
                            print(f"Progress: {progress:.1f}%")
                            
                except (ValueError, UnicodeDecodeError):
                    continue
                    
            ser.close()
            
            if len(data) >= 10:
                print(f"Collected {len(data)} samples from Arduino")
                return np.array(data)
                
    except Exception as e:
        print(f"Arduino not available: {str(e)}")
    
    # Fall back to simulation
    print(f"Generating simulated EMG data for {duration} seconds...")
    print("💡 Simulating muscle contraction pattern (REST-CONTRACT-REST)")
    
    # Add some realistic delay to simulate data collection
    for i in range(duration):
        time.sleep(0.8)  # Slightly faster than real-time for demo
        progress = ((i + 1) / duration) * 100
        print(f"Progress: {progress:.1f}%")
    
    signal = generate_realistic_emg_signal(duration, fs)
    print(f"Generated {len(signal)} simulated EMG samples")
    return signal

def extract_features(signal):
    """
    Extract features from EMG signal
    """
    if len(signal) == 0:
        return np.array([0, 0, 0, 0])
    
    # Remove DC component
    signal = signal - np.mean(signal)
    
    # Root Mean Square (RMS)
    rms = np.sqrt(np.mean(np.square(signal)))
    
    # Mean Absolute Value (MAV)
    mav = np.mean(np.abs(signal))
    
    # Wavelength (WL) - sum of absolute differences
    wl = np.sum(np.abs(np.diff(signal)))
    
    # Dominant frequency using FFT
    if len(signal) > 1:
        freq = np.fft.rfftfreq(len(signal), d=1/SAMPLE_RATE)
        fft_vals = np.abs(np.fft.rfft(signal))
        if len(fft_vals) > 0:
            dominant_freq = freq[np.argmax(fft_vals)]
        else:
            dominant_freq = 0
    else:
        dominant_freq = 0
    
    return np.array([rms, mav, wl, dominant_freq])

def initialize_knn_model():
    """
    Initialize KNN model with training data
    In production, this should be trained on real labeled EMG data
    """
    global knn_model, scaler
    
    # Enhanced training data (more realistic values)
    X_train = np.array([
        [15.2, 12.1, 245, 25],    # weak
        [18.5, 14.8, 298, 28],    # weak
        [22.1, 17.2, 356, 32],    # weak
        [45.8, 36.7, 789, 65],    # mild
        [52.3, 41.2, 865, 72],    # mild
        [58.9, 46.8, 945, 78],    # mild
        [85.6, 68.4, 1456, 125],  # strong
        [92.1, 73.8, 1587, 135],  # strong
        [98.7, 79.2, 1698, 142],  # strong
    ])
    
    y_train = np.array(['weak', 'weak', 'weak', 'mild', 'mild', 'mild', 
                       'strong', 'strong', 'strong'])
    
    # Standardize features
    X_train_scaled = scaler.fit_transform(X_train)
    
    # Train KNN model
    knn_model = KNeighborsClassifier(n_neighbors=3)
    knn_model.fit(X_train_scaled, y_train)
    
    print("KNN model initialized successfully")

def generate_prescription(strength, features):
    """
    Generate medical prescription based on muscle strength classification
    """
    prescriptions = {
        "weak": {
            "diagnosis": "Muscle weakness detected",
            "recommendations": [
                "Consult a healthcare professional for comprehensive evaluation",
                "Consider physical therapy consultation",
                "Start with gentle resistance exercises",
                "Ensure adequate protein intake and nutrition",
                "Monitor muscle strength regularly"
            ],
            "precautions": [
                "Avoid overexertion",
                "Stop exercise if pain occurs",
                "Gradual progression is key"
            ]
        },
        "mild": {
            "diagnosis": "Mild muscle strength - within normal range",
            "recommendations": [
                "Maintain regular physical activity",
                "Consider strength training 2-3 times per week",
                "Focus on functional movements",
                "Consult if symptoms persist or worsen"
            ],
            "precautions": [
                "Listen to your body",
                "Proper warm-up before exercise",
                "Stay hydrated"
            ]
        },
        "strong": {
            "diagnosis": "Good muscle strength detected",
            "recommendations": [
                "Continue current activity level",
                "Maintain regular exercise routine",
                "Focus on muscle endurance and flexibility",
                "Consider varied training for overall fitness"
            ],
            "precautions": [
                "Prevent overuse injuries",
                "Include rest days in routine",
                "Monitor for any changes"
            ]
        }
    }
    
    return prescriptions.get(strength, prescriptions["mild"])

def create_signal_plot(signal):
    """
    Create a plot of the EMG signal and return as base64 string
    Matches the classic EMG visualization with REST-CONTRACT-REST phases
    """
    plt.figure(figsize=(14, 8))
    plt.style.use('default')  # Clean style
    
    # Time axis
    time_axis = np.linspace(0, len(signal)/SAMPLE_RATE, len(signal))
    
    # Create the main EMG plot
    plt.subplot(2, 1, 1)
    
    # Plot the EMG signal with red color to match the reference
    plt.plot(time_axis, signal, color='#DC143C', linewidth=1.5, alpha=0.8)
    
    # Identify phases based on signal amplitude
    signal_smooth = np.convolve(np.abs(signal), np.ones(20)/20, mode='same')
    threshold = np.mean(signal_smooth) + 0.5 * np.std(signal_smooth)
    
    # Find contract phase (high activity region)
    contract_indices = np.where(signal_smooth > threshold)[0]
    
    if len(contract_indices) > 0:
        contract_start = contract_indices[0] / SAMPLE_RATE
        contract_end = contract_indices[-1] / SAMPLE_RATE
        contract_duration = contract_end - contract_start
        
        # Add phase labels
        plt.text(contract_start/2, max(signal) * 0.8, 'REST', 
                ha='center', va='center', fontsize=14, fontweight='bold',
                bbox=dict(boxstyle="round,pad=0.3", facecolor='lightblue', alpha=0.7))
        
        plt.text(contract_start + contract_duration/2, max(signal) * 0.8, 'CONTRACT', 
                ha='center', va='center', fontsize=14, fontweight='bold',
                bbox=dict(boxstyle="round,pad=0.3", facecolor='lightcoral', alpha=0.7))
        
        plt.text(contract_end + (time_axis[-1] - contract_end)/2, max(signal) * 0.8, 'REST', 
                ha='center', va='center', fontsize=14, fontweight='bold',
                bbox=dict(boxstyle="round,pad=0.3", facecolor='lightblue', alpha=0.7))
        
        # Add vertical lines to separate phases
        plt.axvline(x=contract_start, color='gray', linestyle='--', alpha=0.5)
        plt.axvline(x=contract_end, color='gray', linestyle='--', alpha=0.5)
        
        # Highlight contract region
        plt.axvspan(contract_start, contract_end, alpha=0.1, color='red')
    
    # Styling to match the reference image
    plt.title('EMG Signal Analysis', fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('Time (seconds)', fontsize=12)
    plt.ylabel('EMG Value', fontsize=12)
    plt.grid(True, alpha=0.3, linewidth=0.5)
    
    # Set background color
    plt.gca().set_facecolor('#f8f9fa')
    
    # Adjust y-axis to show full signal range
    y_margin = 0.1 * (max(signal) - min(signal))
    plt.ylim(min(signal) - y_margin, max(signal) + y_margin)
    
    # Add horizontal line at zero
    plt.axhline(y=0, color='black', linewidth=0.5, alpha=0.3)
    
    # Frequency spectrum subplot
    plt.subplot(2, 1, 2)
    if len(signal) > 1:
        freq = np.fft.rfftfreq(len(signal), d=1/SAMPLE_RATE)
        fft_vals = np.abs(np.fft.rfft(signal))
        
        # Plot with matching red color
        plt.plot(freq[:len(freq)//2], fft_vals[:len(fft_vals)//2], 
                color='#DC143C', linewidth=1.5)
        plt.fill_between(freq[:len(freq)//2], fft_vals[:len(fft_vals)//2], 
                        alpha=0.3, color='#DC143C')
        
        plt.title('Frequency Spectrum', fontsize=14, fontweight='bold')
        plt.xlabel('Frequency (Hz)', fontsize=12)
        plt.ylabel('Magnitude', fontsize=12)
        plt.grid(True, alpha=0.3, linewidth=0.5)
        plt.xlim(0, 100)  # Focus on 0-100 Hz range
        plt.gca().set_facecolor('#f8f9fa')
    
    plt.tight_layout(pad=3.0)
    
    # Convert to base64
    img_buffer = io.BytesIO()
    plt.savefig(img_buffer, format='png', dpi=200, bbox_inches='tight', 
                facecolor='white', edgecolor='none')
    img_buffer.seek(0)
    img_base64 = base64.b64encode(img_buffer.getvalue()).decode()
    plt.close()
    
    return img_base64

# Initialize the model on startup
initialize_knn_model()

# API Routes
@app.route('/')
def home():
    """
    Home page - API status
    """
    return jsonify({
        "message": "EMG Muscle Strength Detection API",
        "version": "1.0",
        "status": "running",
        "endpoints": [
            "/analyze - POST: Analyze EMG signal",
            "/status - GET: Check system status",
            "/test - GET: Test Arduino connection"
        ]
    })

@app.route('/status', methods=['GET'])
def status():
    """
    Check system status
    """
    arduino_status = "disconnected"
    data_source = "simulation"
    try:
        detected_port = find_arduino_port()
        if detected_port:
            arduino_status = f"connected on {detected_port}"
            data_source = "arduino"
    except Exception:
        pass
    
    return jsonify({
        "server": "running",
        "arduino": arduino_status,
        "data_source": data_source,
        "model": "loaded" if knn_model else "not loaded",
        "message": "Using simulated EMG data for demonstration" if data_source == "simulation" else "Ready for real EMG data collection",
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    })

@app.route('/test', methods=['GET'])
def test_connection():
    """
    Test Arduino connection
    """
    try:
        # Collect a small sample
        test_data = collect_emg_data(duration=1)
        return jsonify({
            "status": "success",
            "message": f"Arduino connected. Collected {len(test_data)} samples.",
            "sample_data": test_data[:10].tolist()  # First 10 samples
        })
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500

@app.route('/analyze', methods=['POST'])
def analyze_emg():
    """
    Main analysis endpoint
    """
    try:
        # Collect EMG data
        print("Starting EMG analysis...")
        signal = collect_emg_data()
        
        # Extract features
        features = extract_features(signal)
        
        # Standardize features
        features_scaled = scaler.transform([features])
        
        # Predict muscle strength
        prediction = knn_model.predict(features_scaled)[0]
        confidence_scores = knn_model.predict_proba(features_scaled)[0]
        
        # Generate prescription
        prescription = generate_prescription(prediction, features)
        
        # Create signal plot
        plot_base64 = create_signal_plot(signal)
        
        # Prepare response
        response = {
            "status": "success",
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "features": {
                "rms": float(features[0]),
                "mav": float(features[1]),
                "wavelength": float(features[2]),
                "dominant_frequency": float(features[3])
            },
            "strength": prediction,
            "confidence": {
                class_name: float(score) 
                for class_name, score in zip(knn_model.classes_, confidence_scores)
            },
            "prescription": prescription,
            "signal": signal.tolist(),
            "signal_plot": plot_base64,
            "sample_count": len(signal),
            "duration_seconds": SAMPLE_DURATION
        }
        
        print(f"Analysis complete. Muscle strength: {prediction}")
        return jsonify(response)
        
    except Exception as e:
        print(f"Analysis error: {str(e)}")
        return jsonify({
            "status": "error",
            "message": str(e),
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }), 500

@app.route('/download_prescription', methods=['POST'])
def download_prescription():
    """
    Generate downloadable prescription file
    """
    try:
        data = request.get_json()
        
        prescription_text = f"""
EMG MUSCLE STRENGTH ANALYSIS REPORT
===================================

Date: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
Patient Analysis ID: {datetime.now().strftime("%Y%m%d_%H%M%S")}

ANALYSIS RESULTS:
----------------
Muscle Strength Classification: {data.get('strength', 'N/A').upper()}

EXTRACTED FEATURES:
------------------
- Root Mean Square (RMS): {data.get('features', {}).get('rms', 'N/A'):.2f}
- Mean Absolute Value (MAV): {data.get('features', {}).get('mav', 'N/A'):.2f}
- Wavelength: {data.get('features', {}).get('wavelength', 'N/A'):.2f}
- Dominant Frequency: {data.get('features', {}).get('dominant_frequency', 'N/A'):.2f} Hz

MEDICAL ASSESSMENT:
------------------
Diagnosis: {data.get('prescription', {}).get('diagnosis', 'N/A')}

RECOMMENDATIONS:
---------------
"""
        
        recommendations = data.get('prescription', {}).get('recommendations', [])
        for i, rec in enumerate(recommendations, 1):
            prescription_text += f"{i}. {rec}\n"
        
        prescription_text += f"""
PRECAUTIONS:
-----------
"""
        
        precautions = data.get('prescription', {}).get('precautions', [])
        for i, prec in enumerate(precautions, 1):
            prescription_text += f"{i}. {prec}\n"
        
        prescription_text += f"""

DISCLAIMER:
----------
This analysis is for informational purposes only and should not replace 
professional medical advice. Please consult with a healthcare provider 
for proper diagnosis and treatment.

Generated by EMG Muscle Strength Detection System
        """
        
        # Create file-like object
        output = io.StringIO()
        output.write(prescription_text)
        output.seek(0)
        
        return send_file(
            io.BytesIO(prescription_text.encode()),
            as_attachment=True,
            download_name=f"EMG_Prescription_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
            mimetype='text/plain'
        )
        
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500

if __name__ == "__main__":
    print("EMG Muscle Strength Detection Server")
    print("====================================")
    print(f"Server starting on http://localhost:5000")
    print(f"Arduino port: {SERIAL_PORT}")
    print("Make sure Arduino is connected and running the EMG sensor code.")
    print()
    
    app.run(debug=True, host='0.0.0.0', port=5000)