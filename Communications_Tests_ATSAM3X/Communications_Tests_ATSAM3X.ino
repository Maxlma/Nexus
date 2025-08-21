#include <Wire.h>
extern TwoWire Wire1;
#define SI7021Address  0x40  // I2C address of SI7021
#define MLX90614Address  0x5A  // Default address for MLX90614

void setup() {
  Wire.begin();
  Wire1.begin();
  SerialUSB.begin(115200);
}

void loop() {
 //TEMP();
 //I2Cscan();
 //Humid();
 I2CspeedTest();
}

////// I2C Scan de Endereço ////////////////////////////
void I2Cscan() {
  //Codigo escaneia dispositivos I2C pendurados na linha
  SerialUSB.println("Scanning for I2C devices...");

  for (byte address = 1; address < 127; ++address) {
    Wire1.beginTransmission(address);
    byte status = Wire1.endTransmission();

    if (status == 0) {
      SerialUSB.print("I2C device found at address 0x");
      if (address < 127)
        SerialUSB.print("0");
      SerialUSB.print(address, HEX);
      SerialUSB.println();
    }
  }
}
///////// I2C Teste de velocidade /////////////////////////////
void I2CspeedTest() {
  // RODAR O CODIGO ANTERIOR PARA SABER O ENDERECO
  int deviceAddress = 0x5A;
  //int deviceAddress = 0x40;



  byte dataToSend[32];
  for (int i = 0; i < 32; i++) {
    dataToSend[i] = i;
  }

  // Start the timer
  unsigned long startTime = micros();

  // Send the data to the I2C device
  Wire1.beginTransmission(deviceAddress);
  Wire1.write(dataToSend, 32);
  Wire1.endTransmission();

  // Stop the timer and calculate the elapsed time
  unsigned long endTime = micros();
  unsigned long elapsedTime = endTime - startTime;
  float freq;
  float freqK;
  // Print the elapsed time
  SerialUSB.print("Elapsed time (us): ");
  SerialUSB.print(elapsedTime);
  freq = 1 / (elapsedTime * 0.000001);
  freqK = (freq / 1000);
  SerialUSB.print("\t");
  SerialUSB.print("Frequency: ");
  SerialUSB.print(freqK);
  SerialUSB.println("kHz");

  // Wait for a moment before testing again
  delay(1000);
}  
void Humid(){
 unsigned int rawTemperature, rawHumidity;
  float temperature, humidity;

  // Request temperature measurement
  Wire1.beginTransmission(SI7021Address);
  Wire1.write(0xE3);
  Wire1.endTransmission();

  delay(50); // Delay for measurement

  Wire1.requestFrom(SI7021Address, 2);
  rawTemperature = Wire1.read() << 8 | Wire1.read();

  // Convert raw temperature to degrees Celsius
  temperature = (((175.72 * rawTemperature) / 65536) - 46.85)/4.2;

  // Request humidity measurement
  Wire1.beginTransmission(SI7021Address);
  Wire1.write(0xE5);
  Wire1.endTransmission();

  delay(50); // Delay for measurement

  Wire1.requestFrom(SI7021Address, 2);
  rawHumidity = Wire1.read() << 8 | Wire1.read();

  // Convert raw humidity to percentage
  humidity = (((125.0 * rawHumidity) / 65536) - 6.0)/4.2;

  SerialUSB.print("Temperature: ");
  SerialUSB.print(temperature);
  SerialUSB.println(" °C");

  SerialUSB.print("Humidity: ");
  SerialUSB.print(humidity);
  SerialUSB.println(" %");

  delay(1000);  // Delay for one second between readings
}

void TEMP(){
  float ambientTemp = readTemperature(MLX90614Address, 0x06);  // Ambient temperature register address: 0x06
  float objectTemp = readTemperature(MLX90614Address, 0x07);   // Object temperature register address: 0x07

  SerialUSB.print("Ambient Temperature: ");
  SerialUSB.print(ambientTemp);
  SerialUSB.println(" °C");

  SerialUSB.print("Object Temperature: ");
  SerialUSB.print(objectTemp);
  SerialUSB.println(" °C");

  delay(100);  // Delay for one second between readings
}

float readTemperature(int deviceAddress, byte registerAddress) {
  // Request temperature data from the MLX90614
  Wire1.beginTransmission(deviceAddress);
  Wire1.write(registerAddress);
  Wire1.endTransmission(false);
  
  // Read the temperature data
  Wire1.requestFrom(deviceAddress, 3);
  
  // Read the temperature bytes
  byte dataLow = Wire1.read();
  byte dataHigh = Wire1.read();
  byte pec = Wire1.read();
  
  // Combine the bytes to get the temperature in degrees Celsius
  int tempData = (dataHigh << 8) | dataLow;
  float temperature = tempData * 0.02 - 273.15;
  
  return temperature;
}
