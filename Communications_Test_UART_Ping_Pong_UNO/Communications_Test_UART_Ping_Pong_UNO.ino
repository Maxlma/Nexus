void setup() {
  Serial.begin(115200); // Initialize serial communication
}

void loop() {
  if (Serial.available() > 0) {
    // Read the value sent from the computer
    if (Serial.available() != 0){
    float value = Serial.parseFloat();
    
    // Multiply the value by 2
    float result = value * 2;
    
    // Send the result back to the computer
    Serial.println(result);
  }
  }
}
