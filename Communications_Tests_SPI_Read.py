import spidev
import RPi.GPIO as GPIO

# Constants
SPI_BUS = 0  # SPI1 is on bus 0
SPI_DEVICE = 0  # Device 0
CHIP_SELECT_PIN = 18  # GPIO pin for chip select
FILENAME = "test.txt"

# Initialize SPI
spi = spidev.SpiDev()
spi.open(SPI_BUS, SPI_DEVICE)
spi.max_speed_hz = 500000  # You may need to adjust this based on your SD card

# Initialize GPIO
GPIO.setmode(GPIO.BCM)
GPIO.setup(CHIP_SELECT_PIN, GPIO.OUT)

# Function to check if the SD card is present
def is_sd_card_present():
    GPIO.output(CHIP_SELECT_PIN, GPIO.LOW)
    response = spi.xfer2([0x40, 0x00, 0x00, 0x00, 0x00, 0x95])
    GPIO.output(CHIP_SELECT_PIN, GPIO.HIGH)
    return (response[0] & 0x01) == 0

# Function to create a file and write data to it
def create_file_and_write_data(filename, data):
    with open(filename, 'w') as file:
        file.write(data)

# Function to read and display data from a file
def read_and_display_data(filename):
    with open(filename, 'r') as file:
        content = file.read()
        print("File Content:")
        print(content)


    
    # Read and display the file content
read_and_display_data(FILENAME)


# Cleanup GPIO and SPI
GPIO.cleanup()
spi.close()

