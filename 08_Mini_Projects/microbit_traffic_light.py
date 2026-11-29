def GreenLightOn():
    global Counter
    pins.digital_write_pin(DigitalPin.P2, 1)
    pins.digital_write_pin(DigitalPin.P1, 0)
    pins.digital_write_pin(DigitalPin.P0, 0)
    Counter = 10
    for index in range(10):
        Counter += -1
        if Counter > 0:
            basic.show_number(Counter)
def YellowLightOn():
    global Counter
    pins.digital_write_pin(DigitalPin.P1, 1)
    pins.digital_write_pin(DigitalPin.P2, 0)
    pins.digital_write_pin(DigitalPin.P0, 0)
    Counter = 4
    for index2 in range(4):
        Counter += -1
        if Counter > 0:
            basic.show_number(Counter)
def RedLightOn():
    global Counter
    pins.digital_write_pin(DigitalPin.P2, 0)
    pins.digital_write_pin(DigitalPin.P1, 0)
    pins.digital_write_pin(DigitalPin.P0, 1)
    Counter = 10
    for index3 in range(10):
        Counter += -1
        if Counter > 0:
            basic.show_number(Counter)
Counter = 0
GreenLightOn()
YellowLightOn()
RedLightOn()

def on_forever():
    pass
basic.forever(on_forever)
