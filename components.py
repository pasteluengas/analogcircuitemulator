import func
import values
import sys
import numpy as np


currentVoltage = 0
currentCurrent = 0
logs = []

def log(fromwho, msg):
    global logs
    logs.append(f"{fromwho}: {msg}")

def initcomponent(s):
    s.isGND = False

def send(fromwho, to):
    global currentVoltage, currentCurrent, logs

    if isinstance(to, resistence):
        for connection in to.pin1:
            if fromwho == connection:
                log(to, f"Received {connection.voltage}v from my pin1")
                to.electricCurrent = (connection.voltage/to.ohms)
                log(to, f"My electric current is {to.electricCurrent}A")
                for connections2 in to.pin2:
                    if connections2.isGND:
                        currentVoltage = 0
                        log(to, f"My pin2 is connected to GND, so the final voltage is 0v")
                    else:
                        send(to, connections2)
                        if not isinstance(connections2, resistence):
                            currentVoltage = connections2.voltage

    if isinstance(to, LEDdiode):
        currentForLed = 0
        if isinstance(fromwho, DCsource):
            currentForLed = fromwho.maxCurrent

        if isinstance(fromwho, resistence):
            currentForLed = fromwho.electricCurrent
            
        if (currentForLed >= to.electricCurrent[0]) and (currentForLed <= to.electricCurrent[-1]):
            to.status = 1
            log(to, f"Im ON and working after receiving {currentForLed}A from {fromwho}")
        elif currentForLed < to.electricCurrent[0]:
            log(to, f"Didn't receive enough current from {fromwho}, received only {currentForLed}A")
        elif currentForLed > to.electricCurrent[-1]:
            to.status = -1
            log(to, f"I died after receiving {currentForLed}A from {fromwho}.")
            print(f"{currentForLed} > {to.electricCurrent[-1]}")

class DCsource:
    def __init__(self, voltage, watts, error=6.7):
        global currentVoltage, currentCurrent, logs
        initcomponent(self)
        self.voltage = func.sumres(voltage ,((voltage/100)*error))
        self.watts = watts
        self.maxCurrent = watts/voltage
        self.output = []

    def run(self):
        global currentVoltage, currentCurrent, logs
        log(self, f"Sending {self.voltage} to {self.output}")
        currentVoltage = self.voltage
        for output in self.output:
            send(self, output)
                

class resistence:
    def __init__(self, ohms, error=5):
        global currentVoltage, currentCurrent, logs
        initcomponent(self)
        self.ohms = func.sumres(ohms ,((ohms/100)*error))
        self.electricCurrent = 0
        self.pin1 = []
        self.pin2 = [] 

class LEDdiode:
    def __init__(self, color):   
        global currentVoltage, currentCurrent, logs
        initcomponent(self)
        if color not in values.LED:
            print("ERROR: Color not in Colors")
            sys.exit()

        self.color = color
        self.voltage = values.LED[color]["voltage"]
        self.electricCurrent = values.LED[color]["current"]
        self.anode = []
        self.catode = []
        # [0 = OFF, 1 = ON, -1 = BROKEN]
        self.status = 0

class GND:
    def __init__(self):
        self.isGND = True

if __name__ == "__main__":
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

    #print(values.LED["blue"]["voltage"])
