from Sensor import Sensor

s1 = Sensor("sensor_temp" , "Temperature")
s2 = Sensor("sensor_humid" , "Humidity")
try :
    s3 = Sensor("device_press" , "Pressure")
except ValueError as e:
    print("Ошибка: " , e)
print("s1.stemp: ", s1.stemp) # Temperature
print("s2.shumid: ", s2.shumid) # Humidity
print("Sensor.registry: ", Sensor.registry )