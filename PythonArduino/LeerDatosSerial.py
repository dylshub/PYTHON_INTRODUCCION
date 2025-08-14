import serial 
import time

arduino=serial.Serial(port='COM3', baudrate=9600, timeout=10)
time.sleep(2)
if arduino.in_waiting > 0:
    data=arduino.readline().decode('UTF-8').strip()
    print("DATOS RECIBIDOS: ", data)