class Motor:

    def __init__(self, gpio, in1, in2, pwm):
        self.in1 = in1
        self.in2 = in2
        self.pwm = pwm
        self.gpio = gpio
        self.gpio.pinMode(self.in1, 'OUTPUT')
        self.gpio.pinMode(self.in2, 'OUTPUT')
        self.gpio.pinMode(self.pwm, 'OUTPUT')

    def start(self, speed: int):
        speed = max(-100, min(100, speed))
        if speed >= 0:
            self.gpio.digitalWrite(self.in1, 1)
            self.gpio.digitalWrite(self.in2, 0)
            self.gpio.analogWrite(self.pwm, speed)
        else:
            self.gpio.digitalWrite(self.in1, 0)
            self.gpio.digitalWrite(self.in2, 1)
            self.gpio.analogWrite(self.pwm, -speed)

    def stop(self):
        self.gpio.digitalWrite(self.in1, 0)
        self.gpio.digitalWrite(self.in2, 0)
        self.gpio.analogWrite(self.pwm, 0)