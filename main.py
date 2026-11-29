import time
from adafruit_servokit import ServoKit

# Initialize the 16-channel board (default I2C address 0x40)
kit = ServoKit(channels=16)

while True:
    for i in range(16):
        # Move servo on channel 0 to 0 degrees
        kit.servo[i].angle = 0
        time.sleep(1)

        # Move servo on channel 0 to 90 degrees
        kit.servo[i].angle = 90
        time.sleep(1)

        # Move servo on channel 0 to 180 degrees
        kit.servo[i].angle = 180
        time.sleep(1)