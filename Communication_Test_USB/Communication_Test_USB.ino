#define led1Pin 2  // LED 1 connected to digital pin 2
#define led2Pin 3  // LED 2 connected to digital pin 3
int analogInputPin = A0;  // Analog input pin


void setup() {
  pinMode(led1Pin, OUTPUT);
  pinMode(led2Pin, OUTPUT);

  // Initialize serial communication
  Serial.begin(115200);
}

void loop() {
  // Read analog sensor value  
  if(Serial.available()>0){
  digitalWrite(led2Pin, LOW);
  digitalWrite(led1Pin, HIGH);
  int sensorValue = analogRead(analogInputPin);
  delay(80);
  digitalWrite(led1Pin, LOW);
  delay(80);

  // Print analog sensor value
  Serial.print("Analog Sensor Value: ");
  digitalWrite(led1Pin, HIGH);
  Serial.println(sensorValue);
    delay(80);
  digitalWrite(led1Pin, LOW);
  }
  else{
  digitalWrite(led1Pin, LOW);
  digitalWrite(led2Pin, HIGH);
  }
}
