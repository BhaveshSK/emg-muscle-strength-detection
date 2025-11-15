# EMG Muscle Strength Detection System 🔬💪

**A Complete Biomedical Engineering Project for College Students**

This comprehensive system demonstrates the integration of biomedical signal processing, machine learning, and web technologies to analyze muscle strength using EMG (Electromyography) signals. Perfect for engineering coursework, research projects, and educational demonstrations.

## 🎯 Learning Objectives

By completing this project, students will learn:
- **Biomedical Signal Processing**: EMG signal acquisition and analysis
- **Machine Learning**: Feature extraction and classification algorithms
- **Full-Stack Development**: Python Flask backend + React frontend
- **Hardware Integration**: Arduino microcontroller programming
- **Data Visualization**: Real-time signal plotting and analysis
- **Medical Applications**: Understanding EMG in clinical contexts

## 🌟 System Overview

This project offers **TWO MODES** of operation:

### 🔧 **Hardware Mode** (Advanced)
- Real EMG sensor + Arduino UNO
- Live muscle signal acquisition
- Professional-grade biomedical setup

### 💻 **Simulation Mode** (Beginner-Friendly)
- **No hardware required!**
- Realistic EMG signal generation
- Perfect for learning and demonstration
- **Recommended for students starting out**

## 📁 Project Structure

```
arduino/
├── 🔬 CORE SYSTEM FILES
│   ├── emg_server_enhanced.py      # Main Flask server (supports both modes)
│   ├── demo_emg.py                 # Quick demo script (no setup needed)
│   ├── requirements.txt            # Python dependencies
│   └── README.md                   # This comprehensive guide
│
├── 🎛️ ARDUINO CODE (Hardware Mode)
│   └── emg_sensor.ino              # Arduino sketch for real EMG collection
│
└── 🌐 WEB INTERFACE
    └── emg-frontend/               # Professional React application
        ├── public/
        │   ├── index.html          # Main HTML template
        │   └── manifest.json       # Web app manifest
        ├── src/
        │   ├── App.js              # Welcome page component
        │   ├── AnalysisPage.js     # Analysis and results page
        │   ├── App.css             # Professional styling
        │   └── index.js            # React entry point
        └── package.json            # Node.js dependencies
```

## 🎓 **For College Students: Choose Your Path**

### 🟢 **Beginner Track (Recommended Start)**
**No hardware needed! Perfect for:**
- First-time biomedical projects
- Software engineering focus
- Quick demonstrations
- Learning signal processing concepts

### 🟡 **Intermediate Track**
**With basic Arduino setup:**
- Hands-on hardware experience
- Real sensor data collection
- Complete biomedical engineering workflow

### 🔴 **Advanced Track**
**Custom hardware modifications:**
- Design your own EMG circuits
- Advanced signal processing
- Research-level implementations

## � **QUICK START FOR STUDENTS**

### ⚡ **Option 1: Instant Demo (0 setup required)**
```bash
# Download the project and run immediately:
cd arduino
python demo_emg.py
```
**Perfect for:** First-time runs, presentations, understanding the concept

### ⚡ **Option 2: Full Web Interface (5-minute setup)**
```bash
# Terminal 1 - Backend
cd arduino
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python emg_server_enhanced.py

# Terminal 2 - Frontend
cd emg-frontend
npm install
npm start
```
**Perfect for:** Interactive analysis, professional interface, project demos

### ⚡ **Option 3: With Real Arduino (Advanced)**
Follow the hardware setup guide below, then use Option 2.

---

## 🛠 Hardware Requirements (Optional - Advanced Mode)

**⚠️ Note for Students:** You can complete this entire project without any hardware using our simulation mode!

### If You Want Real Hardware:
1. **Arduino UNO** (~$20) - Microcontroller board
2. **EMG Sensor Module** (~$30) - MyoWare or AD8226-based sensor
3. **EMG Electrodes** (~$10) - 3 disposable gel electrodes pack
4. **Power Supply** (~$5) - Dual 9V batteries (for EMG sensor)
5. **USB Cable** (~$5) - For Arduino connection
6. **Jumper Wires** (~$5) - For connections

**Total Hardware Cost: ~$75**

### Hardware Setup (Advanced Students Only):

#### EMG Sensor Connections:
```
EMG Sensor Signal Output → Arduino Pin A0
EMG Sensor GND → Arduino GND
EMG Sensor VCC → Arduino 5V (or external power)
```

#### Electrode Placement (Important for Safety):
- **Green (Middle)**: Place on the bulk of the target muscle (e.g., forearm)
- **Red (End)**: Place at one end of the same muscle
- **Yellow (Reference)**: Place on a bony area nearby (e.g., elbow)

**⚠️ Safety Note:** Use only medical-grade electrodes and follow proper safety protocols.

## 💻 Software Requirements (Student-Friendly)

### ✅ **What You Need on Your Computer:**
- **Operating System**: Windows, macOS, or Linux (any modern laptop/desktop)
- **Python**: 3.8+ (Download from [python.org](https://python.org))
- **Node.js**: 16.0+ (Download from [nodejs.org](https://nodejs.org))
- **Code Editor**: VS Code (recommended) or any text editor

### ✅ **Dependencies (Auto-installed):**
- **Python Packages**: Flask, NumPy, Scikit-learn, Matplotlib, PySerial
- **JavaScript Packages**: React, Chart.js, Axios
- **All handled automatically by our setup commands!**

### 🎯 **Estimated Setup Time:**
- **First-time setup**: 10-15 minutes
- **Subsequent runs**: 30 seconds
- **Demo mode**: Instant (0 setup)

## � **STEP-BY-STEP SETUP GUIDE FOR STUDENTS**

### 🎯 **Step 1: Download the Project**
```bash
# Method 1: If you have git
git clone [repository-url]
cd arduino

# Method 2: Download ZIP file
# Extract to your desired folder and navigate to it
cd /path/to/extracted/arduino-folder
```

### 🎯 **Step 2: Choose Your Mode**

#### 🟢 **EASY MODE: Test with Demo First (Recommended)**
```bash
# Just run this - no setup needed!
python demo_emg.py
```
This gives you instant gratification and helps you understand what the system does.

#### 🟡 **FULL MODE: Complete Web Interface**

**Set up Python Backend:**
```bash
# Create virtual environment (good practice!)
python3 -m venv .venv

# Activate it (macOS/Linux)
source .venv/bin/activate

# Activate it (Windows)
.venv\Scripts\activate

# Install all Python packages
pip install -r requirements.txt
```

**Set up React Frontend:**
```bash
# Navigate to frontend directory
cd emg-frontend

# Install all JavaScript packages
npm install

# Go back to main directory
cd ..
```

#### 🔴 **HARDWARE MODE: With Real Arduino (Optional)**

**Only if you have Arduino hardware:**
1. Install [Arduino IDE](https://www.arduino.cc/en/software) or [VS Code with Arduino extension](https://marketplace.visualstudio.com/items?itemName=vsciot-vscode.vscode-arduino)
2. Open `emg_sensor.ino`
3. Connect Arduino UNO via USB
4. Select board: "Arduino UNO"
5. Select correct port (usually auto-detected)
6. Click Upload (→) button

### 🎯 **Step 3: Verify Installation**
```bash
# Test Python setup
python -c "import flask, numpy, sklearn; print('✅ Python setup OK')"

# Test Node.js setup
cd emg-frontend && npm list react && cd ..
```

## 🔧 Configuration

### Serial Port Configuration:
Edit the serial port in `emg_server_enhanced.py`:
```python
# For macOS:
SERIAL_PORT = '/dev/tty.usbmodem1101'

# For Windows:
SERIAL_PORT = 'COM3'  # or COM4, COM5, etc.

# For Linux:
SERIAL_PORT = '/dev/ttyACM0'  # or /dev/ttyUSB0
```

### Auto-Detection:
The system includes automatic port detection, but manual configuration may be needed.

## 🎮 **RUNNING THE SYSTEM - Student Guide**

### 🟢 **Method 1: Quick Demo (Perfect for First Try)**
```bash
# One command - that's it!
cd arduino
python demo_emg.py
```
**What you'll see:**
- Terminal-based analysis
- Realistic EMG signal generation
- Feature extraction results
- Muscle strength classification
- Optional signal plots

### 🟡 **Method 2: Full Web Interface (Impressive for Presentations)**

**Step 1: Start the Backend Server**
```bash
cd arduino
source .venv/bin/activate  # (or .venv\Scripts\activate on Windows)
python emg_server_enhanced.py
```
**✅ Success message:** "Server starting on http://localhost:5000"

**Step 2: Start the Frontend (New Terminal)**
```bash
cd arduino/emg-frontend
npm start
```
**✅ Success message:** Opens browser to http://localhost:3000

**Step 3: Use the System**
1. **Welcome Page:** Click "Start Analysis"
2. **Analysis Page:** Click "Analyze Muscle Strength"  
3. **Wait 3 seconds:** System generates/collects EMG data
4. **View Results:** 
   - Beautiful signal visualization (REST-CONTRACT-REST pattern)
   - Feature extraction values
   - Muscle strength classification (Strong/Mild/Weak)
   - Professional medical report
   - Downloadable prescription

### 🔴 **Method 3: With Real Hardware (Advanced)**
Same as Method 2, but:
1. Connect Arduino UNO via USB first
2. Upload `emg_sensor.ino` to Arduino
3. Attach EMG electrodes to your forearm
4. System automatically detects hardware and uses real data

---

## 🎯 **What Students Will Learn**

### **During Setup:**
- Python virtual environments and package management
- Node.js and npm ecosystem
- Full-stack application architecture
- Version control and project organization

### **During Usage:**
- Biomedical signal processing concepts
- Machine learning feature extraction
- REST vs. CONTRACT muscle phases
- Medical data interpretation
- Web development with React and Flask

### **Technical Skills Gained:**
- **Python**: Flask, NumPy, SciKit-Learn, Matplotlib
- **JavaScript**: React, Chart.js, Axios
- **Hardware**: Arduino programming, sensor interfacing
- **Data Science**: Signal processing, classification algorithms
- **Web Development**: Full-stack application development

## � **System Features (What You'll Build)**

### 📊 **Signal Processing & Analysis**
- **Realistic EMG Simulation**: Generates authentic muscle signals
- **Real-time Data Collection**: 200 Hz sampling rate (with hardware)
- **Automatic Phase Detection**: Identifies REST-CONTRACT-REST patterns
- **Digital Signal Processing**: Noise filtering and signal conditioning

### 🧠 **Machine Learning Implementation**
- **Feature Extraction**: 
  - **RMS (Root Mean Square)**: Overall muscle activation power
  - **MAV (Mean Absolute Value)**: Average signal magnitude
  - **Wavelength**: Signal complexity and variability measure
  - **Dominant Frequency**: Primary frequency component analysis
- **KNN Classification**: K-Nearest Neighbors algorithm for strength assessment
- **Three Categories**: Weak, Mild, Strong muscle strength classification
- **Confidence Scoring**: Probability estimates for each prediction

### 🌐 **Professional Web Interface**
- **Modern React Frontend**: Responsive, mobile-friendly design
- **Real-time Visualization**: Interactive signal plots with phase labeling
- **Medical-Grade Styling**: Professional healthcare application appearance
- **Dual Visualization**: Both static matplotlib plots and interactive Chart.js graphs

### 📋 **Medical Report Generation**
- **Automated Diagnosis**: Based on EMG feature analysis
- **Personalized Recommendations**: Tailored exercise and therapy suggestions
- **Safety Guidelines**: Precautions and contraindications
- **Downloadable Reports**: Professional PDF-style prescriptions
- **Timestamp Documentation**: Complete audit trail

### 🔧 **Technical Excellence**
- **Dual Operation Modes**: Hardware and simulation modes
- **Auto-Detection**: Automatic Arduino port discovery
- **Error Handling**: Graceful fallback to simulation mode
- **RESTful API**: Clean backend architecture with JSON responses
- **Cross-Platform**: Works on Windows, macOS, and Linux

## 🔬 Understanding the Results

### Muscle Strength Classifications:

#### Strong 💪
- **Characteristics**: High signal amplitude, good muscle activation
- **Recommendations**: Maintain current activity level, focus on endurance
- **RMS Range**: Typically > 80

#### Mild 👍
- **Characteristics**: Moderate signal strength, normal range
- **Recommendations**: Regular exercise, strength training 2-3x/week
- **RMS Range**: Typically 40-80

#### Weak ⚠️
- **Characteristics**: Low signal amplitude, possible weakness
- **Recommendations**: Consult healthcare professional, gentle exercises
- **RMS Range**: Typically < 40

### Key Features Explained:

- **RMS**: Indicates overall muscle activation strength
- **MAV**: Shows average muscle activity level
- **Wavelength**: Measures signal variability and control
- **Frequency**: Indicates muscle fiber type and fatigue

## 🆘 **Troubleshooting Guide for Students**

### 🟢 **Common Setup Issues**

#### **Python Issues:**
```bash
# Problem: "python not found"
# Solution: Try python3 instead
python3 demo_emg.py

# Problem: Permission denied
# Solution: Use virtual environment
python3 -m venv .venv
source .venv/bin/activate  # Then try again

# Problem: Package installation fails
# Solution: Update pip first
pip install --upgrade pip
pip install -r requirements.txt
```

#### **Node.js Issues:**
```bash
# Problem: "npm not found" 
# Solution: Install Node.js from nodejs.org

# Problem: Package installation slow/fails
# Solution: Clear cache and retry
npm cache clean --force
rm -rf node_modules package-lock.json
npm install

# Problem: Port already in use
# Solution: Kill existing processes or use different port
npm start -- --port 3001
```

#### **System-Specific Issues:**

**Windows Students:**
```bash
# Use backslashes for paths
cd arduino\emg-frontend

# Activate virtual environment differently
.venv\Scripts\activate

# May need to allow scripts
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

**macOS Students:**
```bash
# May need to install command line tools
xcode-select --install

# Permission issues with Arduino
sudo chmod 666 /dev/tty.usbmodem*
```

**Linux Students:**
```bash
# Add user to dialout group for Arduino access
sudo usermod -a -G dialout $USER
# Then log out and log back in

# Install additional dependencies if needed
sudo apt-get install python3-dev python3-pip nodejs npm
```

### 🟡 **Runtime Issues**

#### **"Arduino not found" (Using Hardware Mode):**
```bash
# Check available ports
python -c "import serial.tools.list_ports; [print(p.device, p.description) for p in serial.tools.list_ports.comports()]"

# Common solutions:
1. Reconnect Arduino USB cable
2. Try different USB port
3. Restart Arduino IDE if open
4. Check drivers are installed
```

#### **Web Interface Issues:**
```bash
# Backend not responding
1. Check if server is running (should show "Server starting...")
2. Try: curl http://localhost:5000/status
3. Restart with: python emg_server_enhanced.py

# Frontend not loading
1. Check if npm start opened browser
2. Manually go to: http://localhost:3000
3. Check terminal for error messages
4. Try: npm run build (then npm start)
```

#### **Analysis Fails:**
- **In Simulation Mode**: Should never fail - contact instructor if it does
- **In Hardware Mode**: 
  1. Check electrode connections
  2. Verify Arduino is sending data
  3. System will automatically fall back to simulation

### 🔴 **Getting Help**

#### **For Instructor/TA:**
1. **Always mention which mode you're using** (Demo/Web/Hardware)
2. **Include error messages** (copy-paste the exact text)
3. **State your operating system** (Windows/macOS/Linux)
4. **Show what you tried** (list the commands you ran)

#### **Self-Help Checklist:**
- [ ] Did you activate the virtual environment?
- [ ] Are both backend and frontend running?
- [ ] Did you install all dependencies?
- [ ] Are you in the correct directory?
- [ ] Did you try the demo mode first?

#### **Emergency Fallback:**
If nothing works, you can always run:
```bash
python demo_emg.py
```
This should work on any system with Python installed!

## 📈 Customization

### Adjusting ML Model:
Edit training data in `emg_server_enhanced.py`:
```python
# Modify training data with your own labeled samples
X_train = np.array([
    [rms, mav, wl, freq],  # weak sample
    # ... add your data
])
y_train = np.array(['weak', 'mild', 'strong'])
```

### Sampling Parameters:
```python
# In emg_server_enhanced.py
SAMPLE_DURATION = 3  # seconds
SAMPLE_RATE = 200    # Hz

# In emg_sensor.ino
const int SAMPLE_DELAY = 5;  // milliseconds
```

### UI Customization:
Modify colors and styling in `App.css` to match your preferences.

## ⚠️ Safety & Disclaimers

### Important Notes:
- This system is for **educational and research purposes only**
- **Not intended for medical diagnosis or treatment**
- Always consult healthcare professionals for medical advice
- Ensure proper electrode placement to avoid skin irritation
- Use only medical-grade electrodes

### Electrical Safety:
- Use battery power for EMG sensor (not mains power)
- Ensure proper grounding
- Check all connections before use
- Stop immediately if any discomfort occurs

## 🔧 **Customization & Extensions (Advanced Students)**

### 🎯 **Easy Customizations**

#### **Change Analysis Parameters:**
```python
# In emg_server_enhanced.py, modify these constants:
SAMPLE_DURATION = 5    # Extend to 5 seconds
SAMPLE_RATE = 500      # Higher resolution sampling

# Modify simulation strength levels:
def classify_strength(features):
    rms = features[0]
    if rms < 25:        # Make "weak" threshold stricter
        return "weak", 0.85
    elif rms < 80:      # Adjust "mild" range
        return "mild", 0.90
    else:
        return "strong", 0.88
```

#### **Customize the Interface:**
```css
/* In emg-frontend/src/App.css, change colors: */
.main-title {
    background: linear-gradient(135deg, #your-color1, #your-color2);
}

.start-button {
    background: linear-gradient(135deg, #your-brand-color1, #your-brand-color2);
}
```

#### **Add Your Own Muscle Strength Thresholds:**
```python
# In emg_server_enhanced.py, modify the ML model training data:
X_train = np.array([
    [15.2, 12.1, 245, 25],    # weak - add your measurements
    [45.8, 36.7, 789, 65],    # mild - from real data
    [85.6, 68.4, 1456, 125],  # strong - from your experiments
])
```

### 🎯 **Project Extensions (For Extra Credit)**

#### **1. Multi-Muscle Analysis**
- Modify Arduino code to read from multiple analog pins
- Add muscle group selection in the web interface
- Compare strength across different muscles

#### **2. Historical Tracking**
- Add database storage (SQLite) for patient records
- Create progress tracking over time
- Generate trend analysis reports

#### **3. Advanced Signal Processing**
```python
# Add more sophisticated features:
def extract_advanced_features(signal):
    # Zero crossing rate
    zcr = len([1 for i in range(1, len(signal)) if signal[i-1] * signal[i] < 0])
    
    # Spectral centroid
    fft_vals = np.abs(np.fft.rfft(signal))
    freq = np.fft.rfftfreq(len(signal), d=1/SAMPLE_RATE)
    spectral_centroid = np.sum(freq * fft_vals) / np.sum(fft_vals)
    
    return [rms, mav, wl, dominant_freq, zcr, spectral_centroid]
```

#### **4. Different ML Algorithms**
```python
# Try different classifiers:
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC

# Replace KNN with Random Forest:
model = RandomForestClassifier(n_estimators=100)
```

#### **5. Mobile App Integration**
- Create React Native mobile app
- Add Bluetooth connectivity for wireless EMG sensors
- Implement real-time mobile analysis

### 🎯 **Research Project Ideas**

1. **Fatigue Detection**: Analyze how EMG signals change during muscle fatigue
2. **Rehabilitation Monitoring**: Track recovery progress over weeks/months  
3. **Sport Performance**: Analyze different athletic movements
4. **Accessibility Applications**: EMG-controlled prosthetics or computer interfaces
5. **Comparative Studies**: Compare different muscle groups or demographics

### 🎯 **Technical Challenges**

#### **Advanced Signal Processing:**
- Implement IIR/FIR filters for noise reduction
- Add real-time frequency domain analysis
- Implement wavelet transforms for time-frequency analysis

#### **Machine Learning Improvements:**
- Implement deep learning with TensorFlow/PyTorch
- Add unsupervised clustering for pattern discovery
- Create personalized models that adapt to individual users

#### **System Architecture:**
- Add real-time streaming with WebSockets
- Implement microservices architecture
- Add cloud deployment with Docker containers

## 🎓 **Assessment & Grading Rubric (For Instructors)**

### **Basic Implementation (60-70%)**
- [ ] Successfully runs demo mode
- [ ] Understands EMG signal components
- [ ] Can explain feature extraction process
- [ ] Demonstrates basic system functionality

### **Standard Implementation (70-85%)**
- [ ] Sets up full web interface
- [ ] Modifies system parameters
- [ ] Explains machine learning classification
- [ ] Creates professional presentation of results

### **Advanced Implementation (85-95%)**
- [ ] Implements hardware mode with real Arduino
- [ ] Adds custom features or modifications
- [ ] Demonstrates deep understanding of signal processing
- [ ] Provides thoughtful analysis of results

### **Exceptional Work (95-100%)**
- [ ] Significant system extensions or improvements
- [ ] Novel research applications or insights
- [ ] Professional-quality documentation and code
- [ ] Contributes back to the project

## 🤝 Contributing

Feel free to contribute to this project by:
- Reporting bugs and issues
- Suggesting new features
- Improving documentation
- Adding support for different EMG sensors
- Enhancing the machine learning model

## 📚 Additional Resources

### Learning Materials:
- [EMG Signal Processing Basics](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4396137/)
- [Arduino EMG Projects](https://www.instructables.com/circuits/arduino/projects/)
- [Machine Learning for Biomedical Signals](https://www.coursera.org/learn/biomedical-signal-processing)

### Hardware Suppliers:
- [SparkFun MyoWare Sensor](https://www.sparkfun.com/products/13723)
- [Adafruit EMG Sensor](https://www.adafruit.com/product/1746)
- [Medical Electrodes](https://www.amazon.com/s?k=EMG+electrodes)

## 📄 License

This project is open-source and available under the MIT License. Feel free to use, modify, and distribute according to the license terms.

## 🆘 Support

If you encounter issues or need help:
1. Check the troubleshooting section above
2. Verify all hardware connections
3. Ensure all software dependencies are installed
4. Test each component individually
5. Check the GitHub issues for similar problems

---

---

## 🎯 **Quick Reference for Students**

### **Just Want to See It Work?**
```bash
python demo_emg.py
```

### **Want the Full Experience?**
```bash
# Terminal 1
source .venv/bin/activate
python emg_server_enhanced.py

# Terminal 2  
cd emg-frontend && npm start
```

### **Need Help?**
1. Read the troubleshooting section above
2. Try the demo mode first
3. Check that all dependencies are installed
4. Ask your instructor/TA with specific error messages

### **Want to Go Further?**
- Check the customization section for project extensions
- Look at the research project ideas for inspiration
- Consider the technical challenges for advanced coursework

---

**Happy EMG Analysis! 🔬💪**

*Built by students, for students. Perfect for biomedical engineering coursework!*

**Educational Disclaimer:** This tool is for educational and research purposes only. Always consult healthcare professionals for medical advice.