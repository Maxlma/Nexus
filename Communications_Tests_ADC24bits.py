#!/usr/bin/python
# -*- coding:utf-8 -*-
import time
import ADS1256
import RPi.GPIO as GPIO
import matplotlib.pyplot as plt

# Initialize Matplotlib
plt.ion()
fig, ax = plt.subplots()
data = []

try:
    ADC = ADS1256.ADS1256()
    ADC.ADS1256_init()

    while(1):
        ADC_Value = ADC.ADS1256_GetAll()
        #value = (ADC_Value[0]*5.0/0x7fffff)
        value2 = ADC_Value[0]
        #print ("0 ADC = %lf"%(ADC_Value[0]*5.0/0x7fffff))
        print (value2)
#         print ("1 ADC = %lf"%(ADC_Value[1]*5.0/0x7fffff))
#         print ("2 ADC = %lf"%(ADC_Value[2]*5.0/0x7fffff))
#         print ("3 ADC = %lf"%(ADC_Value[3]*5.0/0x7fffff))
#         print ("4 ADC = %lf"%(ADC_Value[4]*5.0/0x7fffff))
#         print ("5 ADC = %lf"%(ADC_Value[5]*5.0/0x7fffff))
#         print ("6 ADC = %lf"%(ADC_Value[6]*5.0/0x7fffff))
#         print ("7 ADC = %lf"%(ADC_Value[7]*5.0/0x7fffff))
        #print ("\33[9A")
        
        data.append(value2)
        
        # Plot the data
        ax.clear()
        ax.plot(data)
        ax.set_title("ADS1256 Data")
        plt.pause(0.00001)
        time.sleep(0.00001)


except :
    GPIO.cleanup()
    print ("\r\nProgram end     ")
    exit()