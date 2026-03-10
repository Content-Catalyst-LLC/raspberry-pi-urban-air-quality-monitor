import time
import board
import busio
import adafruit_bme280

i2c = busio.I2C(board.SCL, board.SDA)
bme280 = adafruit_bme280.Adafruit_BME280_I2C(i2c)

while True:
    temperature = bme280.temperature
    humidity = bme280.humidity
    pressure = bme280.pressure

    print("Temperature:", temperature)
    print("Humidity:", humidity)
    print("Pressure:", pressure)

    time.sleep(10)
