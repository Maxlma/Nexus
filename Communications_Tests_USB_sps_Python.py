import serial
import time

# Configure the serial port
ser = serial.Serial("/dev/ttyUSB0",115200)  # Adjust the COM port accordingly

# Variables to track samples and time
sample_count = 0
start_time = time.time()

try:
    while True:
        # Read a line from the serial port
        line = ser.readline().decode().strip()
        if line:
            # Increment the sample count
            sample_count += 1
            
            # Check if 1 second has passed
            elapsed_time = time.time() - start_time
            if elapsed_time >= 1:
                # Print the samples per second
                print("Samples per second:", sample_count)
                
                # Reset counters for the next second
                sample_count = 0
                start_time = time.time()

except KeyboardInterrupt:
    pass

# Close the serial port
ser.close()
