import atexit
from alphabot2pi.gpio import GPIOController
from alphabot2pi.motors import Motor
from alphabot2pi.sensors import IR_front
from time import sleep


LEFT_IN1 = 13
LEFT_IN2 = 12
LEFT_EN = 6

# in1 in2 поменял местами чтоб не инвертировать направление для зеркального
RIGHT_IN1 = 21
RIGHT_IN2 = 20
RIGHT_EN = 26

# датчики препятствий спереди
IR_FRONT_LEFT_DATA = 16
IR_FRONT_RIGHT_DATA = 19

def delay(milliseconds: int):
    seconds: float = milliseconds / 1000.0
    sleep(seconds)

class Alphabot:
    def __init__(self):
        self.gpio = GPIOController()    # создаём объект - GPIO контроллер
        self.gpio.open()                # получаем handle как атрибут контроллера

        self.motor1 = Motor(self.gpio, LEFT_IN1, LEFT_IN2, LEFT_EN)
        self.motor2 = Motor(self.gpio, RIGHT_IN1, RIGHT_IN2, RIGHT_EN)

        self.IRL = IR_front(self.gpio, IR_FRONT_LEFT_DATA)
        self.IRR = IR_front(self.gpio, IR_FRONT_RIGHT_DATA)

        atexit.register(self.close)     # при закрытии программы - закрывает контроллер

    def close(self):
        # если уже закрыт - выход
        if self.gpio.handle is None:
            return
        # с такой конструкцией контроллер будет закрыт даже если stop() выдаст исключение
        try:
            self.stop()
        finally:
            self.gpio.close()

    def start(self, speed: int):
        self.motor1.start(speed)
        self.motor2.start(speed)

    def stop(self):
        self.motor1.stop()
        self.motor2.stop()

    # положительное направление - направо
    def rotate(self, speed: int):
        self.motor1.start(speed)
        self.motor2.start(-speed)

