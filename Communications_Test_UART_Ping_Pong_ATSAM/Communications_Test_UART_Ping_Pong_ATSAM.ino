void setup() {
  SerialUSB.begin(115200);     // Initialize serial communication for communication with PC
  Serial2.begin(115200);    // Initialize Serial2 for communication with Arduino Uno
}

void loop() {
  // Check for data from the PC via the native USB port
  if (SerialUSB.available() > 0) {
    float value = SerialUSB.parseFloat();
    
    // Forward the value to Arduino Uno via Serial2
    Serial2.println(value);
    
    // Wait for a response from Arduino Uno
    while (Serial2.available() == 0) {
      // Wait for data to be received
    }
    if (Serial2.available() != 0){
    // Read the response from Arduino Uno
    float result = Serial2.parseFloat();
    
    // Send the result back to the PC via the native USB port
    SerialUSB.println(result);
    }
  }
}
