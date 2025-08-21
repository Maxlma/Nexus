import matplotlib.pyplot as plt
import matplotlib.animation as animation
import ADS1256

# Parameters
x_len = 200         # Number of points to display
y_range = [10, 16777]  # Range of possible Y values to display

# Create figure for plotting
fig = plt.figure()
ax = fig.add_subplot()
xs = list(range(0, 200))
ys = [0] * x_len
ax.set_ylim(y_range)


# Create a blank line. We will update the line in animate
line, = ax.plot(xs, ys)

# Add labels
plt.title('ADC24 Bits')
plt.xlabel('Samples')
plt.ylabel('Bits Levels')

ADC = ADS1256.ADS1256()
ADC.ADS1256_init()
# This function is called periodically from FuncAnimation
def animate(i, ys):


    ADC_Value = ADC.ADS1256_GetAll()
    value = (int(ADC_Value[0]/500))
    print(value)
    # Add y to list
    ys.append(value)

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
