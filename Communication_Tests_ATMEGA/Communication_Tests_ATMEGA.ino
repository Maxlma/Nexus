#include <Wire.h>
#define SI7021Address  0x40  // I2C address of SI7021
#define MLX90614Address  0x5A  // Default address for MLX90614

void setup() {
  Wire.begin();
  Serial.begin(115200);
}

void loop() {
 //TEMP();
 //I2Cscan();
 Humid();
 //I2CspeedTest();
}

////// I2C Scan de Endereço ////////////////////////////
void I2Cscan() {
  //Codigo escaneia dispositivos I2C pendurados na linha
  Serial.println("Scanning for I2C devices...");

  for (byte address = 1; address < 127; ++address) {
    Wire.beginTransmission(address);
    byte status = Wire.endTransmission();

    if (status == 0) {
      Serial.print("I2C device found at address 0x");
      if (address < 127)
        Serial.print("0");
      Serial.print(address, HEX);
      Serial.println();
    }
  }
}
///////// I2C Teste de velocidade /////////////////////////////
void I2CspeedTest() {
  // RODAR O CODIGO ANTERIOR PARA SABER O ENDERECO
  //int deviceAddress = 0x5A; //temp
  int deviceAddress = 0x40; // umid



  byte dataToSend[32];
  for (int i = 0; i < 32; i++) {
    dataToSend[i] = i;
  }

  // Start the timer
  unsigned long startTime = micros();

  // Send the data to the I2C device
  Wire.beginTransmission(deviceAddress);
  Wire.write(dataToSend, 32);
  Wire.endTransmission();

  // Stop the timer and calculate the elapsed time
  unsigned long endTime = micros();
  unsigned long elapsedTime = endTime - startTime;
  float freq;
  float freqK;
  // Print the elapsed time
  Serial.print("Elapsed time (us): ");
  Serial.print(elapsedTime);
  freq = 1 / (elapsedTime * 0.000001);
  freqK = (freq / 1000);
  Serial.print("\t");
  Serial.print("Frequency: ");
  Serial.print(freqK);
  Serial.println("kHz");

  // Wait for a moment before testing again
  delay(1000);
}  
void Humid(){
 unsigned int rawTemperature, rawHumidity;
  float temperature, humidity;

  // Request temperature measurement
  Wire.beginTransmission(SI7021Address);
  Wire.write(0xE3);
  Wire.endTransmission();

  delay(50); // Delay for measurement

  Wire.requestFrom(SI7021Address, 2);
  rawTemperature = Wire.read() << 8 | Wire.read();

  // Convert raw temperature to degrees Celsius
  temperature = (((175.72 * rawTemperature) / 65536) - 46.85)/4.2;

  // Request humidity measurement
  Wire.beginTransmission(SI7021Address);
  Wire.write(0xE5);
  Wire.endTransmission();

  delay(50); // Delay for measurement

  Wire.requestFrom(SI7021Address, 2);
  rawHumidity = Wire.read() << 8 | Wire.read();

  // Convert raw humidity to percentage
  humidity = (((125.0 * rawHumidity) / 65536) - 6.0)/4.2;

  Serial.print("Temperature: ");
  Serial.print(temperature);
  Serial.println(" °C");

  Serial.print("Humidity: ");
  Serial.print(humidity);
  Serial.println(" %");

  delay(1000);  // Delay for one second between readings
}

void TEMP(){
  float ambientTemp = readTemperature(MLX90614Address, 0x06);  // Ambient temperature register address: 0x06
  float objectTemp = readTemperature(MLX90614Address, 0x07);   // Object temperature register address: 0x07

  Serial.print("Ambient Temperature: ");
  Serial.print(ambientTemp);
  Serial.println(" °C");

  Serial.print("Object Temperature: ");
  Serial.print(objectTemp);
  Serial.println(" °C");

  delay(100);  // Delay for one second between readings
}

float readTemperature(int deviceAddress, byte registerAddress) {
  // Request temperature data from the MLX90614
  Wire.beginTransmission(deviceAddress);
  Wire.write(registerAddress);
  Wire.endTransmission(false);
  
  // Read the temperature data
  Wire.requestFrom(deviceAddress, 3);
  
  // Read the temperature bytes
  byte dataLow = Wire.read();
  byte dataHigh = Wire.read();
  byte pec = Wire.read();
  
  // Combine the bytes to get the temperature in degrees Celsius
  int tempData = (dataHigh << 8) | dataLow;
  float temperature = tempData * 0.02 - 273.15;
  
  return temperature;
}
