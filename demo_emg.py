#!/usr/bin/env python3
"""
EMG Demo Script - No Arduino Required
=====================================

This script demonstrates the EMG analysis system using simulated data.
Perfect for testing and demonstration without any hardware setup.

Usage:
    python demo_emg.py

Features:
- Generates realistic EMG signals
- Shows REST-CONTRACT-REST pattern
- Performs feature extraction
- Classifies muscle strength
- Displays results in terminal
"""

import numpy as np
import matplotlib.pyplot as plt
import time
from datetime import datetime

def generate_demo_emg_signal(duration=3, fs=200):
    """Generate realistic EMG signal for demo"""
    total_samples = int(duration * fs)
    
    # Initialize with baseline noise (rest state)
    baseline_noise = np.random.normal(0, 5, total_samples)
    signal = baseline_noise + 512  # Center around 512
    
    # Define contract phase (middle 40% of the signal)
    contract_start = int(0.3 * total_samples)
    contract_end = int(0.7 * total_samples)
    contract_samples = contract_end - contract_start
    
    # Generate muscle contraction signal
    contract_time = np.linspace(0, contract_samples/fs, contract_samples)
    
    # Create realistic EMG burst pattern
    frequency_components = [50, 80, 120, 150]  # Hz
    amplitudes = [100, 80, 60, 40]  # Decreasing amplitudes
    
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
    
    # Add some random spikes
    num_spikes = np.random.randint(3, 8)
    for _ in range(num_spikes):
        spike_location = np.random.randint(contract_start, contract_end)
        spike_amplitude = np.random.randint(50, 150)
        signal[spike_location] += spike_amplitude
    
    # Ensure values are within reasonable range
    signal = np.clip(signal, 0, 1023)
    
    return signal.astype(int)

def extract_features(signal):
    """Extract EMG features"""
    if len(signal) == 0:
        return np.array([0, 0, 0, 0])
    
    # Remove DC component
    signal = signal - np.mean(signal)
    
    # Root Mean Square (RMS)
    rms = np.sqrt(np.mean(np.square(signal)))
    
    # Mean Absolute Value (MAV)
    mav = np.mean(np.abs(signal))
    
    # Wavelength (WL)
    wl = np.sum(np.abs(np.diff(signal)))
    
    # Dominant frequency
    if len(signal) > 1:
        freq = np.fft.rfftfreq(len(signal), d=1/200)
        fft_vals = np.abs(np.fft.rfft(signal))
        if len(fft_vals) > 0:
            dominant_freq = freq[np.argmax(fft_vals)]
        else:
            dominant_freq = 0
    else:
        dominant_freq = 0
    
    return np.array([rms, mav, wl, dominant_freq])

def classify_strength(features):
    """Simple rule-based classification"""
    rms = features[0]
    
    if rms < 30:
        return "weak", 0.85
    elif rms < 70:
        return "mild", 0.90
    else:
        return "strong", 0.88

def generate_prescription(strength):
    """Generate medical prescription"""
    prescriptions = {
        "weak": {
            "diagnosis": "Muscle weakness detected",
            "recommendations": [
                "Consult a healthcare professional for comprehensive evaluation",
                "Consider physical therapy consultation",
                "Start with gentle resistance exercises"
            ]
        },
        "mild": {
            "diagnosis": "Mild muscle strength - within normal range",
            "recommendations": [
                "Maintain regular physical activity",
                "Consider strength training 2-3 times per week",
                "Focus on functional movements"
            ]
        },
        "strong": {
            "diagnosis": "Good muscle strength detected",
            "recommendations": [
                "Continue current activity level",
                "Maintain regular exercise routine",
                "Focus on muscle endurance and flexibility"
            ]
        }
    }
    return prescriptions.get(strength, prescriptions["mild"])

def create_plot(signal):
    """Create and display EMG plot"""
    plt.figure(figsize=(12, 8))
    
    # Time axis
    time_axis = np.linspace(0, len(signal)/200, len(signal))
    
    # Main plot
    plt.subplot(2, 1, 1)
    plt.plot(time_axis, signal, color='#DC143C', linewidth=1.5)
    
    # Identify phases
    signal_smooth = np.convolve(np.abs(signal), np.ones(20)/20, mode='same')
    threshold = np.mean(signal_smooth) + 0.5 * np.std(signal_smooth)
    contract_indices = np.where(signal_smooth > threshold)[0]
    
    if len(contract_indices) > 0:
        contract_start = contract_indices[0] / 200
        contract_end = contract_indices[-1] / 200
        
        # Add phase labels
        plt.text(contract_start/2, max(signal) * 0.8, 'REST', 
                ha='center', va='center', fontsize=12, fontweight='bold',
                bbox=dict(boxstyle="round,pad=0.3", facecolor='lightblue', alpha=0.7))
        
        plt.text(contract_start + (contract_end-contract_start)/2, max(signal) * 0.8, 'CONTRACT', 
                ha='center', va='center', fontsize=12, fontweight='bold',
                bbox=dict(boxstyle="round,pad=0.3", facecolor='lightcoral', alpha=0.7))
        
        plt.text(contract_end + (time_axis[-1] - contract_end)/2, max(signal) * 0.8, 'REST', 
                ha='center', va='center', fontsize=12, fontweight='bold',
                bbox=dict(boxstyle="round,pad=0.3", facecolor='lightblue', alpha=0.7))
        
        # Add vertical lines
        plt.axvline(x=contract_start, color='gray', linestyle='--', alpha=0.5)
        plt.axvline(x=contract_end, color='gray', linestyle='--', alpha=0.5)
        
        # Highlight contract region
        plt.axvspan(contract_start, contract_end, alpha=0.1, color='red')
    
    plt.title('EMG Signal Analysis - Demo Mode', fontsize=16, fontweight='bold')
    plt.xlabel('Time (seconds)')
    plt.ylabel('EMG Value')
    plt.grid(True, alpha=0.3)
    
    # Frequency spectrum
    plt.subplot(2, 1, 2)
    freq = np.fft.rfftfreq(len(signal), d=1/200)
    fft_vals = np.abs(np.fft.rfft(signal))
    plt.plot(freq[:len(freq)//2], fft_vals[:len(fft_vals)//2], color='#DC143C')
    plt.fill_between(freq[:len(freq)//2], fft_vals[:len(fft_vals)//2], alpha=0.3, color='#DC143C')
    plt.title('Frequency Spectrum')
    plt.xlabel('Frequency (Hz)')
    plt.ylabel('Magnitude')
    plt.grid(True, alpha=0.3)
    plt.xlim(0, 100)
    
    plt.tight_layout()
    plt.show()

def main():
    """Main demo function"""
    print("🔬 EMG Muscle Strength Detection - Demo Mode")
    print("=" * 50)
    print("📍 No Arduino required - using simulated data")
    print()
    
    # Simulate data collection
    print("📊 Generating EMG signal...")
    for i in range(3):
        time.sleep(0.8)
        print(f"   Progress: {((i+1)/3)*100:.0f}%")
    
    # Generate signal
    signal = generate_demo_emg_signal()
    print(f"✅ Generated {len(signal)} samples")
    print()
    
    # Extract features
    print("🔍 Extracting features...")
    features = extract_features(signal)
    
    print(f"   • RMS: {features[0]:.2f}")
    print(f"   • MAV: {features[1]:.2f}")
    print(f"   • Wavelength: {features[2]:.2f}")
    print(f"   • Dominant Frequency: {features[3]:.2f} Hz")
    print()
    
    # Classify
    print("🧠 Classifying muscle strength...")
    strength, confidence = classify_strength(features)
    print(f"   • Classification: {strength.upper()}")
    print(f"   • Confidence: {confidence*100:.1f}%")
    print()
    
    # Generate prescription
    prescription = generate_prescription(strength)
    print("📋 Medical Assessment:")
    print(f"   • Diagnosis: {prescription['diagnosis']}")
    print("   • Recommendations:")
    for rec in prescription['recommendations']:
        print(f"     - {rec}")
    print()
    
    # Show timestamp
    print(f"⏰ Analysis completed: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    # Ask to show plot
    show_plot = input("📈 Display signal plot? (y/n): ").lower().strip()
    if show_plot == 'y' or show_plot == 'yes':
        create_plot(signal)
    
    print("\n✨ Demo completed successfully!")
    print("💡 To run the full web interface, use: python emg_server_enhanced.py")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⏹️  Demo interrupted by user")
    except Exception as e:
        print(f"\n❌ Error: {e}")