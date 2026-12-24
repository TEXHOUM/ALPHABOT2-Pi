import lgpio

class GPIOController:

    def __init__(self):
        self.handle = None
        self.active_pwm_pins = set()   # множество, а не список, чтобы хранить только уникальные значения
        self.pin_modes = {}         # захваченные пины - с режимом I/O

    # функция для начала работы, вызывается в классе с роботом
    def open(self):
        if self.handle is not None:
            return
        # Открываем GPIO-контроллер №0 если не открыт
        self.handle = lgpio.gpiochip_open(0)

    # функция для возврата gpio штук в исходное состояние
    def close(self):
        # если контроллер уже закрыт - выходим
        if self.handle is None:
            return
        # выключаем весь шим
        for pin in self.active_pwm_pins:
            lgpio.tx_pwm(self.handle, pin, 100, 0)
        # освобождаем все пины
        for pin in self.pin_modes.keys():
            lgpio.gpio_free(self.handle, pin)

        lgpio.gpiochip_close(self.handle)  # This closes a gpiochip device.
        self.handle = None
        # очищаем списки чтобы избежать ошибок если в одной программе закроют и откроют контроллер
        self.active_pwm_pins.clear()
        self.pin_modes.clear()
        self.handle = None


    def pinMode(self, pin: int, mode: str, pull=None):
        current_mode = self.pin_modes.get(pin)
        # если опечатка - возвращаем ошибку и выходим
        if mode not in ("INPUT", "OUTPUT", "INPUT_PULLUP", "INPUT_PULLDOWN"):
            raise ValueError(f"Unknown pin mode: {mode}")

        # если пин уже в этом режиме - выходим
        if current_mode == mode:
            return

        # если пин захвачен - выключаем ШИМ если есть и освобождаем
        if current_mode is not None:

            if pin in self.active_pwm_pins:
                lgpio.tx_pwm(self.handle, pin, 100, 0)
                self.active_pwm_pins.discard(pin)

            lgpio.gpio_free(self.handle, pin)
            del self.pin_modes[pin]

        if mode == "OUTPUT":
            lgpio.gpio_claim_output(self.handle, pin)
        elif mode == "INPUT":
            lgpio.gpio_claim_input(self.handle, pin)
        elif mode == "INPUT_PULLUP":
            lgpio.gpio_claim_input(self.handle, pin, lgpio.SET_PULL_UP)
        elif mode == "INPUT_PULLDOWN":
            lgpio.gpio_claim_input(self.handle, pin, lgpio.SET_PULL_DOWN)

        self.pin_modes[pin] = mode  # записываем номер пина и режим

    def digitalWrite(self, pin: int, value: bool):
        lgpio.gpio_write(self.handle, pin, value)

    def analogWrite(self, pin: int, value: int):
        value = max(0, min(100, value))
        lgpio.tx_pwm(self.handle, pin, 100, value)
        # если значение не 0 - записываем, если 0 - вычёркиваем
        if value > 0:
            self.active_pwm_pins.add(pin)
        else:
            self.active_pwm_pins.discard(pin)

    def digitalRead(self, pin: int):
        return lgpio.gpio_read(self.handle, pin)