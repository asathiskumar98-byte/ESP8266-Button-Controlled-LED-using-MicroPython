import machine
#GPIO2 = LED1
#GPIO0 = Pushbutton
led = machine.Pin(2,machine.Pin.OUT)
button = machine.Pin(0,machine.Pin.IN)

while True:
    if(button.value() == 0):
        led.value(0)
    else:
        led.value(1)