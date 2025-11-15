/*
  EMG Muscle Strength Detection - Arduino Code
  
  This code reads EMG signals from an analog sensor connected to pin A0
  and sends the data via serial communication for processing by the Python server.
  
  Hardware Setup:
  - EMG sensor analog output -> Arduino A0
  - EMG sensor GND -> Arduino GND
  - EMG sensor VCC -> Arduino 5V (or external power as per sensor requirements)
  
  Electrode Placement:
  - Green (middle): On the bulk of the muscle (e.g., forearm)
  - Red (end): At one end of the same muscle
  - Yellow (reference): On a bony/non-muscular area (e.g., elbow)
*/

// Pin definitions
const int EMG_PIN = A0;           // Analog pin for EMG sensor
const int LED_PIN = 13;           // Built-in LED for status indication

// Sampling parameters
const int SAMPLE_RATE = 200;      // Samples per second (200 Hz)
const int SAMPLE_DELAY = 5;       // Delay in milliseconds (1000/200 = 5ms)

// Variables for signal processing
int emgValue = 0;                 // Raw EMG reading
unsigned long lastSampleTime = 0; // For timing control

void setup() {
  // Initialize serial communication
  Serial.begin(9600);
  
  // Initialize pins
  pinMode(EMG_PIN, INPUT);
  pinMode(LED_PIN, OUTPUT);
  
  // Initial LED blink to indicate setup complete
  for(int i = 0; i < 3; i++) {
    digitalWrite(LED_PIN, HIGH);
    delay(200);
    digitalWrite(LED_PIN, LOW);
    delay(200);
  }
  
  // Print startup message
  Serial.println("EMG Sensor Initialized");
  Serial.println("Starting data acquisition...");
  
  lastSampleTime = millis();
}

void loop() {
  // Check if it's time for the next sample
  if (millis() - lastSampleTime >= SAMPLE_DELAY) {
    // Read EMG value from analog pin
    emgValue = analogRead(EMG_PIN);
    
    // Send data via serial (Python server will read this)
    Serial.println(emgValue);
    
    // Visual feedback - LED brightness based on EMG signal strength
    int ledBrightness = map(emgValue, 0, 1023, 0, 255);
    analogWrite(LED_PIN, ledBrightness);
    
    // Update timing
    lastSampleTime = millis();
  }
}

/*
  Additional functions for advanced signal processing (optional)
  Uncomment and modify as needed for your specific EMG sensor
*/

/*
// Function to apply a simple moving average filter
int movingAverage(int newValue) {
  static int readings[10];  // Array to store last 10 readings
  static int index = 0;     // Current position in array
  static int total = 0;     // Running total
  
  // Remove oldest reading from total
  total -= readings[index];
  
  // Add new reading
  readings[index] = newValue;
  total += newValue;
  
  // Move to next position
  index = (index + 1) % 10;
  
  // Return average
  return total / 10;
}

// Function to detect muscle activation threshold
bool isMusclActivated(int emgValue) {
  const int THRESHOLD = 100;  // Adjust based on your sensor and setup
  return emgValue > THRESHOLD;
}
*/