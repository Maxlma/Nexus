#define led1 2
#define led2 3
void setup() {
  pinMode(led1, OUTPUT);
  pinMode(led2, OUTPUT);
  Serial.begin(115200);
}

void loop() {
  // Get the current time in microseconds
  unsigned long startTime = micros();

  // Send a test message over the serial port
  Serial.println("Testing serial communication speed...");
  digitalWrite(led1, HIGH);

  // Wait for a response from the computer
  while (!Serial.available()) {}

  // Get the time taken to receive the response
  unsigned long endTime = micros();

  // Calculate the communication speed in bytes per second
  float speed = (float)strlen("Testing serial communication speed...") / ((endTime - startTime) / 1000000.0);
  speed = speed*0.008;
  // Print the communication speed
  Serial.print("Communication speed: ");
  Serial.print(speed);
  Serial.println(" mbps");
  digitalWrite(led1, LOW);

  // Wait for a moment before sending the next test message
  delay(2000);
}
