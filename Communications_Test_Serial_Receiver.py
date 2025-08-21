import matplotlib.pyplot as plt
import matplotlib.animation as animation
import serial
import RPi.GPIO as GPIO


# Set up the GPIO mode and pins
GPIO.setmode(GPIO.BCM)
RX_PIN = 14  # GPIO14 (TX from the device you're communicating with)
TX_PIN = 15  # GPIO15 (RX to the device you're communicating with)
SerialIn = serial.Serial(port='/dev/ttyS0', baudrate=115200, timeout=1)
# Parameters
x_len = 500         # Number of points to display
y_range = [0, 1040]  # Range of possible Y values to display

# Create figure for plotting
fig = plt.figure()
ax = fig.add_subplot(1, 1, 1)
xs = list(range(0, 500))
ys = [0] * x_len
ax.set_ylim(y_range)



# Create a blank line. We will update the line in animate
line, = ax.plot(xs, ys)

# Add labels
plt.title('SERIAL RECORDING')
plt.xlabel('Samples')
plt.ylabel('Level')

# This function is called periodically from FuncAnimation
def animate(i, ys):

    # Read temperature (Celsius) from TMP102
    try:
            inRaw = SerialIn.readline()
            inInt = int(inRaw)
    except:
            inInt = 0
    temp_c = round(inInt, 2)
    myString = str(inInt)
#     b = open("/media/nexus/SSD/data.txt","a")
#     b.write(myString)
#     b.write('\n')
#     b.close()
# 
#     f = open("/media/nexus/SSD/data.txt","r")
#     content = f.read()
#     print(content)
#     f.close()

    # Add y to list
    ys.append(temp_c)

    # Limit y list to set number of items
    ys = ys[-x_len:]

    # Update line with new Y values
    line.set_ydata(ys)

    return line,

# Set up plot to call animate() function periodically
ani = animation.FuncAnimation(fig,
    animate,
    fargs=(ys,),
    interval=50,
    blit=True)
plt.show()
