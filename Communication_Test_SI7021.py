import time
import board
import adafruit_si7021

# Initialize I2C communication
i2c = board.I2C()

# Create an SI7021 object
si7021 = adafruit_si7021.SI7021(i2c)

try:
    while True:
        # Read temperature and humidity
        temperature = si7021.temperature
        humidity = si7021.relative_humidity

        print("Temperature: {:.2f} °C".format(temperature))
        print("Humidity: {:.2f}%".format(humidity))

        # Delay between readings
        time.sleep(2)

except KeyboardInterrupt:
    pass
