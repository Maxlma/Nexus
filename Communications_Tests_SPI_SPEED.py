import spidev
import RPi.GPIO as GPIO
import time

# Set the chip select (CS) pin
CS_PIN = 18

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

# Function to measure write speed
def measure_write_speed():
    block_size = 512  # Block size in bytes
    num_blocks = 10  # Number of blocks to write

    data_to_write = [i % 256 for i in range(block_size * num_blocks)]

    start_time = time.time()
    for block_num in range(num_blocks):
        write_block(block_num, data_to_write[block_num * block_size : (block_num + 1) * block_size])
    end_time = time.time()

    total_bytes_written = block_size * num_blocks
    write_speed = total_bytes_written / (end_time - start_time)
    print("Write Speed:", write_speed, "bytes per second")

# Function to measure read speed
def measure_read_speed():
    block_size = 512  # Block size in bytes
    num_blocks = 10  # Number of blocks to read

    start_time = time.time()
    for block_num in range(num_blocks):
        read_block(block_num, block_size)
    end_time = time.time()

    total_bytes_read = block_size * num_blocks
    read_speed = total_bytes_read / (end_time - start_time)
    print("Read Speed:", read_speed, "bytes per second")

# Main code
try:
    # Measure write speed
    print("Measuring write speed...")
    measure_write_speed()

    # Measure read speed
    print("Measuring read speed...")
    measure_read_speed()

except KeyboardInterrupt:
    pass

finally:
    spi.close()
    GPIO.cleanup()
