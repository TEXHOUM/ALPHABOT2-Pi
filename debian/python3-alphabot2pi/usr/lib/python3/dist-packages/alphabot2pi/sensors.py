class IR_front:

    def __init__(self, gpio, data_pin):
        self.gpio = gpio
        self.data_pin = data_pin
        self.gpio.pinMode(self.data_pin, 'INPUT_PULLUP')

    def is_clear(self):
        return self.gpio.digitalRead(self.data_pin) == 1