from flask import Flask, request, jsonify
import serial
import numpy as np
from sklearn.neighbors import KNeighborsClassifier
import time

app = Flask(__name__)

# Example: open serial port for Arduino (change as needed)
SERIAL_PORT = '/dev/ttyACM0'  # Change for your system (Windows: 'COM3', Linux: '/dev/ttyACM0')
BAUDRATE = 9600

def collect_emg_data(duration=3, fs=200):
    ser = serial.Serial(SERIAL_PORT, BAUDRATE)
    data = []
    start_time = time.time()
    while time.time() - start_time < duration:
        line = ser.readline().decode('utf-8').strip()
        try:
            value = int(line)
            data.append(value)
        except:
            continue
    ser.close()
    return np.array(data)

def extract_features(signal):
    rms = np.sqrt(np.mean(np.square(signal)))
    mav = np.mean(np.abs(signal))
    wl = np.sum(np.abs(np.diff(signal)))
    freq = np.fft.rfftfreq(len(signal), d=1/200)
    fft_vals = np.abs(np.fft.rfft(signal))
    dominant_freq = freq[np.argmax(fft_vals)]
    return np.array([rms, mav, wl, dominant_freq])

# Dummy KNN model and muscle strength mapping for demonstration
# In production, train your KNN on labeled EMG data!
knn = KNeighborsClassifier(n_neighbors=3)
X_train = np.array([[0.5,1,2,20],[1,2,3,40],[2,3,4,100]]) # fake features
y_train = np.array(['weak','mild','strong'])
knn.fit(X_train, y_train)

@app.route('/analyze', methods=['POST'])
def analyze_emg():
    signal = collect_emg_data()
    features = extract_features(signal)
    prediction = knn.predict([features])[0]
    prescription = {
        "weak": "Consult a doctor for muscle strengthening exercises.",
        "mild": "Light exercise is recommended; consult if symptoms persist.",
        "strong": "No issues detected. Keep up regular activity."
    }
    return jsonify({
        "features": {
            "rms": features[0],
            "mav": features[1],
            "wavelength": features[2],
            "dominant_frequency": features[3]
        },
        "strength": prediction,
        "prescription": prescription[prediction],
        "signal": signal.tolist()
    })

if __name__ == "__main__":
    app.run(debug=True)
