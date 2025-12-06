from random import randint, randrange
from lib.led_controller import LedControl
from time import sleep

led: LedControl = LedControl(led_pin=13, led_matrix_col=5, led_matrix_rows=5)

for led_number in range(led.num_leds):
    R: int = 0
    G: int = 0
    B: int = 10
    print(f"R={R} G={G} B={B}")
    led.set_matrix_led_values(led_number=led_number, value=(R, G, B))

for i in range(10000):
    R: int = randint(0, 10)
    G: int = randint(0, 10)
    B: int = randint(0, 10)
    print(f"R={R} G={G} B={B}")
    led.set_matrix_led_values(
        led_number=randrange(1, led.num_leds),
        value=(R, G, B),
    )
    sleep(0.1)
    led.set_matrix_led_values(
        led_number=randrange(1, led.num_leds),
        value=(0, 0, 10),
    )
