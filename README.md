# MicroPython Rover

This project is a remote-controlled rover built with MicroPython on an ESP32. It features a web-based remote control interface to drive the rover, control a LED matrix, and a buzzer. The rover is also equipped with an ultrasonic sensor for distance measurements.

## Features

- **Remote Control:** A web interface to control the rover's movements (forward, backward, left, right, crab-walking, and stop).
- **LED Matrix:** Control a 5x5 LED matrix.
- **Buzzer:** Play a predefined melody.
- **Ultrasonic Sensor:** Measure distance and display it on the web interface.
- **Web Server:** A lightweight web server (`MicroWebSrv`) running on the ESP32 to serve the remote control interface.
- **Temperature Sensor:** Shows the internal temperature of the ESP32 chip.

## Hardware

- [Elecrow Mbits ESP32](https://www.hackster.io/news/elecrow-s-mbits-is-a-micro-bit-inspired-educational-microcontroller-board-built-around-an-esp32-4ba9e50f78f2)
- Motor driver
- DC motors
- 5x5 LED matrix
- Buzzer
- Ultrasonic sensor (like HC-SR04)
- Servo motor

## Software

- **MicroPython:** The project is written in MicroPython.
- **MicroWebSrv:** A lightweight web server for MicroPython.

## Project Structure

```
.
├── src
│   ├── app
│   │   ├── boot.py               # Connects to WiFi
│   │   ├── main.py               # Main application logic and web server
│   │   ├── lib
│   │   │   ├── buzzer_controller.py
│   │   │   ├── led_controller.py
│   │   │   ├── micro_web_server.py
│   │   │   ├── motor_controller.py
│   │   │   ├── servo_controller.py
│   │   │   └── ultrasonic_controller.py
│   │   └── www                   # Web root for the server
│   └── lib
└── pyproject.toml
```

## How to Use

1. **Flash MicroPython:** Flash the MicroPython firmware onto your ESP32 board.
2. **Install Dependencies:** Use `uv` to install the dependencies listed in `pyproject.toml`:
   ```bash
   uv pip install -r requirements.txt
   ```
3. **Configure WiFi:** Update the WiFi credentials in `src/app/boot.py`.
4. **Deploy:** Use a tool like `mpremote` to upload the files from the `src/app` directory to your ESP32.
5. **Connect:** Connect to the same WiFi network as the ESP32.
6. **Control:** Open a web browser and navigate to the IP address of your ESP32 to access the remote control interface.
