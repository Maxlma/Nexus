import spidev
import RPi.GPIO as GPIO
import time

# Set the chip select (CS) pin
CS_PIN = 18

# File to write and read data
FILE_NAME = "data.txt"

# Initialize SPI
spi = spidev.SpiDev()
spi.open(0, 1)  # Use bus 0, device 1
spi.max_speed_hz = 500000  # Set SPI speed

# Initialize chip select (CS) pin
GPIO.setmode(GPIO.BCM)
GPIO.setup(CS_PIN, GPIO.OUT)
GPIO.output(CS_PIN, GPIO.HIGH)  # Disable the chip select initially

# SD card commands
CMD_READ = 17
CMD_WRITE = 24

# Function to enable chip select
def select():
    GPIO.output(CS_PIN, GPIO.LOW)

# Function to disable chip select
def deselect():
    GPIO.output(CS_PIN, GPIO.HIGH)

# Function to send a command to the SD card
def send_command(command, address):
    cmd = [command | 0x40, address >> 24, (address >> 16) & 0xFF, (address >> 8) & 0xFF, address & 0xFF, 0x95]
    spi.xfer2(cmd)

# Function to read a block from the SD card
def read_block(block_num, block_size):
    select()
    send_command(CMD_READ, block_num)
    spi.xfer2([0xFF] * 8)  # Dummy clocks
    data = spi.readbytes(block_size)
    deselect()
    return data

# Function to write a block to the SD card
def write_block(block_num, data):
    select()
    send_command(CMD_WRITE, block_num)
    spi.xfer2([0xFF] * 8)  # Dummy clocks
    spi.xfer2(data)
    deselect()

# Function to record data
def record_data():
    print("Type something and press Enter to record:")
    data = input()
    with open(FILE_NAME, "w") as file:
        file.write(data)
    print("Data recorded successfully.")

# Function to read and display recorded data
def read_data():
    try:
        with open(FILE_NAME, "r") as file:
            data = file.read()
            print("Recorded Data:")
            print(data)
    except FileNotFoundError:
        print("No data recorded yet.")

# Main code
try:
    record_data()
    read_data()

except KeyboardInterrupt:
    pass

finally:
    spi.close()
    GPIO.cleanup()
