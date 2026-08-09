import components

gnd = GND()
volts9 = DCsource(9, 1)
r150 = resistence(330)
myLed = LEDdiode("blue")

r150.pin1.append(volts9)
volts9.output.append(r150)

r150.pin2.append(myLed)
myLed.anode.append(r150)

myLed.catode.append(gnd)

print("Resistencia de " + str(r150.ohms) + "ohms")
print("fuente DC de " + str(volts9.voltage) + "v")
print("LED de color " + str(myLed.color) + " de " + str(myLed.voltage) + "v")
print("-------------------------------")

volts9.run()

for log in logs:
    print(log)
