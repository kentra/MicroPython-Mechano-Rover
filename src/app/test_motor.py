from lib.motor_controller import MotorControl
from time import sleep

motor: MotorControl = MotorControl()


motor.front_left(255)
motor.front_right(255)
motor.rear_left(255)
motor.rear_right(255)
sleep(2)

for i in range(10):
    motor.reset_all_channels()
    motor.front_left(255)
    motor.front_right(255)
    motor.rear_left(255, reverse=True)
    motor.rear_right(255, reverse=True)
    sleep(2)
    motor.reset_all_channels()
    motor.front_left(255, reverse=True)
    motor.front_right(255, reverse=True)
    motor.rear_left(255)
    motor.rear_right(255)
    sleep(2)


motor.reset_all_channels()
motor.front_left(255, reverse=True)
motor.front_right(255)
motor.rear_left(255, reverse=True)
motor.rear_right(255)
sleep(2)
motor.reset_all_channels()
motor.front_left(255)
motor.front_right(255, reverse=True)
motor.rear_left(255)
motor.rear_right(255, reverse=True)
sleep(2)
