import serial

ser = serial.Serial("/dev/serial0", baudrate=9600, timeout=2)

def read_pm_data():
    data = ser.read(32)

    if len(data) >= 32 and data[0] == 0x42 and data[1] == 0x4d:
        pm1 = data[10] * 256 + data[11]
        pm25 = data[12] * 256 + data[13]
        pm10 = data[14] * 256 + data[15]

        return pm1, pm25, pm10

if __name__ == "__main__":
    values = read_pm_data()
    if values:
        print("PM1.0:", values[0])
        print("PM2.5:", values[1])
        print("PM10:", values[2])
    else:
        print("No valid PM data read.")
