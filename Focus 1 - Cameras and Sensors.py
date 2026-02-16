##############################################################
# Ultrasonic Assignment
# 
# Cyron Gray and Kayla Riggall
#
# This program uses a Raspberry Pi with an ultrasonic
# distance sensor to measure how far away an object 
# is and control two LEDs based on that distance.
##############################################################
import RPi.GPIO as GPIO
import time
from time import sleep
GPIO.setmode(GPIO.BCM)



GPIO.setup(17, GPIO.OUT)
GPIO.setup(12, GPIO.OUT)
GPIO.setup(19, GPIO.OUT)
GPIO.setup(27, GPIO.IN)

TRIGGER_TIME = 0.00001
TrigPin = 19
EchoPin = 27

while True:
    #Setting high and low
    GPIO.output(TrigPin, GPIO.LOW)
    time.sleep(0.000002)
    GPIO.output(TrigPin, GPIO.HIGH)
    time.sleep(0.00001)
    GPIO.output(TrigPin, GPIO.LOW)
    #wait for soundwave return
    
    
    while GPIO.input(EchoPin) == GPIO.LOW:
        start = time.time()
        
    
    while GPIO.input(EchoPin) == GPIO.HIGH:
        end = time.time()
        
    print (start)
    print(end - start)

    duration = end - start
    distance = (34300 * duration) / 2
    
    print(f"The distance is {distance:.2f} cm")

    if distance < 6:
        GPIO.output(12, GPIO.HIGH)
        GPIO.output(17, GPIO.LOW)
    elif distance <= 10:
        GPIO.output(17, GPIO.HIGH)
        GPIO.output(12, GPIO.LOW)
    else:
        GPIO.output(17, GPIO.LOW)
        GPIO.output(12, GPIO.LOW)
        
    time.sleep(2)
    

    