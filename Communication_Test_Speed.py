#sudo pip3 install gpiozero
# instalar gpiozero via Tools-> package mananger

from gpiozero import DigitalOutputDevice
import time

# Define the pin connected to the I2S clock
i2s_clock_pin = 3  # Replace with the actual pin number you are using

# Create a DigitalOutputDevice to toggle the pin
i2s_clock = DigitalOutputDevice(i2s_clock_pin)

try:
    start_time = time.time()

    # Toggle the pin for 10 seconds and count the number of toggles
    toggle_count = 0
    while time.time() - start_time < 10:
        i2s_clock.toggle()
        toggle_count += 1

    end_time = time.time()

    # Calculate the frequency (toggle count / elapsed time)
    frequency = toggle_count / (end_time - start_time)
    print("Approximate I2S speed: {:.2f} Hz".format(frequency))

except KeyboardInterrupt:
    pass

finally:

    # Cleanup and stop toggling the pin
    i2s_clock.close()
