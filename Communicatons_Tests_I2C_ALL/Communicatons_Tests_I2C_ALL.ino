#include <Adafruit_MLX90614.h> // Adafruit temperature sensor library
#include <Wire.h>
//#include <SparkFun_MS5803_I2C.h> // Click here to get the library: http://librarymanager/All#SparkFun_MS5803-14BA
Adafruit_MLX90614 mlx = Adafruit_MLX90614();
//MS5803 sensor(ADDRESS_HIGH);




void setup()
{
  Wire.begin();
  Wire.setClock( 400000UL);
  Serial.begin(115200);
  mlx.begin();
 // sensor.reset();
 // sensor.begin();

}

void loop()
{
  //I2CTemp();
  //I2CPressure();
  I2Cscan();
  //I2CspeedTest();

}

//// I2c TEMPERATURA //////////////////////////////////////
void I2CTemp() {
  Serial.print("Ambiente = ");
  Serial.print(mlx.readAmbientTempC());
  Serial.print("\t");

  Serial.print("Objeto = ");
  Serial.print(mlx.readObjectTempC());
  Serial.println();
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

  delay(5000);  // Delay for 5 seconds before scanning again
}
///////// I2C Teste de velocidade /////////////////////////////
void I2CspeedTest() {
  // RODAR O CODIGO ANTERIOR PARA SABER O ENDERECO
  int deviceAddress = 0x5A;
  //int deviceAddress = 0x76;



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

//void I2CPressure() {
//  double pressure_abs, pressure_relative, pressure_baseline;
//  pressure_abs = sensor.getPressure(ADC_4096);
//  Serial.print("Pressao em miliBar: ");
//  Serial.println(pressure_abs);
//
//}
