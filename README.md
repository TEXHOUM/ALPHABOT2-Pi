# Библиотека для управления роботом Waveshare AlphaBot 2 на Raspberry Pi

Данная библиотека предоставляет единый интерфейс для управления моторами и передними инфракрасными датчиками робота Waveshare AlphaBot 2, подключённого к Raspberry Pi.

## Установка и запуск на Raspberry Pi

Помимо исходников, библиотека распространяется в виде Debian-пакета. Для его установки необходимо передать файл `.deb` на Raspberry Pi и установить его с помощью `apt`.
Скачать пакет можно в разделе [Releases](https://github.com/TEXHOUM/ALPHABOT2-Pi/releases).

### Передача библиотеки на Raspberry Pi

На компьютере, где находится собранный пакет, выполните:

```bash
scp python3-alphabot2pi_*_all.deb USER@RPI_IP:~
```

Замените `USER` на имя пользователя Raspberry Pi, а `RPI_IP` — на IP-адрес платы.

Подключитесь к Raspberry Pi и установите пакет:

```bash
ssh USER@RPI_IP
sudo apt install ./python3-alphabot2pi_*_all.deb
```

Необходимая зависимость `python3-lgpio` будет установлена автоматически, если она доступна в подключённых репозиториях системы.

### Запуск собственной программы

Создайте на Raspberry Pi файл Python, например `main.py`, и подключите библиотеку:

```python
from alphabot2pi import Alphabot, delay

bot = Alphabot()
```

После этого можно использовать методы управления роботом.

Передать файл программы с компьютера на Raspberry Pi можно командой:

```bash
scp main.py USER@RPI_IP:~
```

Для запуска используйте:

```bash
ab2 main.py
```

Команда `ab2` запускает программу системным интерпретатором Python (`/usr/bin/python3`). При использовании системного Python программу также можно запустить напрямую: `python3 main.py`.

**Важно:** в одной программе следует создавать только один экземпляр `Alphabot`.

При обычном завершении программы библиотека автоматически останавливает моторы и освобождает GPIO. Для явного управления очисткой ресурсов можно вызвать `bot.close()` вручную. Повторный вызов безопасен.

---

## Управление движением робота

Библиотека предоставляет методы для движения вперёд и назад, остановки и поворота на месте.

### Движение вперёд и назад

```python
bot.start(50)   # Движение вперёд со скоростью 50
bot.start(-50)  # Движение назад со скоростью 50
```

Скорость ограничивается диапазоном от **-100 до 100**. Отрицательное значение задаёт обратное направление вращения моторов.

### Остановка робота

```python
bot.stop()  # Остановка обоих моторов
```

### Поворот на месте

```python
bot.rotate(30)   # Поворот направо
bot.rotate(-30)  # Поворот налево
```

Положительное значение скорости поворачивает робота направо, отрицательное — налево. Чем больше абсолютное значение, тем выше скорость вращения.

---

## Управление отдельными моторами

Каждый мотор также доступен отдельно:

- `bot.motor1` — левый мотор
- `bot.motor2` — правый мотор

### Запуск и остановка моторов

```python
bot.motor1.start(40)   # Запуск левого мотора
bot.motor2.start(60)   # Запуск правого мотора

bot.motor1.stop()      # Остановка левого мотора
bot.motor2.stop()      # Остановка правого мотора
```

Значение скорости в методе `start()` ограничивается диапазоном от **-100 до 100**. Отрицательное значение меняет направление вращения.

---

## Передние инфракрасные датчики препятствий

Библиотека предоставляет доступ к двум передним ИК-датчикам робота:

- `bot.IRL` — левый датчик
- `bot.IRR` — правый датчик

### Проверка наличия препятствия

```python
left_clear = bot.IRL.is_clear()
right_clear = bot.IRR.is_clear()
```

Метод `is_clear()` возвращает `True`, если датчик не сообщает о препятствии, и `False`, если датчик сработал.

### Пример использования

```python
while bot.IRL.is_clear() and bot.IRR.is_clear():
    delay(10)  # Небольшая пауза между проверками

bot.stop()  # Остановка при срабатывании одного из датчиков
```

---

## Функция задержки

Для выполнения паузы между действиями используется функция `delay()`. Она принимает продолжительность задержки в миллисекундах.

```python
delay(1000)  # Пауза на 1 секунду
```

---

## Пример программы

```python
from alphabot2pi import Alphabot, delay

bot = Alphabot()

# проезд прямо
bot.start(30)
delay(1000)
bot.stop()
delay(500)

# поворот налево
bot.rotate(-30)
delay(500)
bot.stop()
```


---

# Library for Controlling the Waveshare AlphaBot 2 Robot on Raspberry Pi

This library provides a unified interface for controlling the motors and front infrared sensors of the Waveshare AlphaBot 2 robot connected to a Raspberry Pi.
You can download the package in the section [Releases](https://github.com/TEXHOUM/ALPHABOT2-Pi/releases)

## Installation and Setup on Raspberry Pi

In addition to the source code, the library is distributed as a Debian package. To install it, transfer the `.deb` file to the Raspberry Pi and install it using `apt`.

### Transferring the Library to Raspberry Pi

On the computer where the built package is located, run:

```bash
scp python3-alphabot2pi_*_all.deb USER@RPI_IP:~
```

Replace `USER` with the Raspberry Pi username and `RPI_IP` with the board's IP address.

Connect to the Raspberry Pi and install the package:

```bash
ssh USER@RPI_IP
sudo apt install ./python3-alphabot2pi_*_all.deb
```

The required `python3-lgpio` dependency will be installed automatically if it is available in the system's configured repositories.

### Running Your Own Program

Create a Python file on the Raspberry Pi, for example `main.py`, and import the library:

```python
from alphabot2pi import Alphabot, delay

bot = Alphabot()
```

You can then use the robot control methods.

You can transfer the program file from your computer to the Raspberry Pi using:

```bash
scp main.py USER@RPI_IP:~
```

To run it, use:

```bash
ab2 main.py
```

The `ab2` command runs the program using the system Python interpreter (`/usr/bin/python3`). When using the system Python interpreter, you can also run the program directly: `python3 main.py`.

**Important:** only one `Alphabot` instance should be created in a program.

When the program exits normally, the library automatically stops the motors and releases the GPIO pins. To explicitly manage resource cleanup, you can call `bot.close()` manually. Calling it more than once is safe.

---

## Robot Movement Control

The library provides methods for moving forward and backward, stopping, and turning in place.

### Moving Forward and Backward

```python
bot.start(50)   # Move forward at speed 50
bot.start(-50)  # Move backward at speed 50
```

The speed is limited to a range from **-100 to 100**. A negative value sets the motors to rotate in the reverse direction.

### Stopping the Robot

```python
bot.stop()  # Stop both motors
```

### Turning in Place

```python
bot.rotate(30)   # Turn right
bot.rotate(-30)  # Turn left
```

A positive speed value turns the robot to the right, while a negative value turns it to the left. The greater the absolute value, the higher the turning speed.

---

## Controlling Individual Motors

Each motor is also available individually:

- `bot.motor1` — left motor
- `bot.motor2` — right motor

### Starting and Stopping Motors

```python
bot.motor1.start(40)   # Start the left motor
bot.motor2.start(60)   # Start the right motor

bot.motor1.stop()      # Stop the left motor
bot.motor2.stop()      # Stop the right motor
```

The speed value in the `start()` method is limited to a range from **-100 to 100**. A negative value reverses the direction of rotation.

---

## Front Infrared Obstacle Sensors

The library provides access to the robot's two front IR sensors:

- `bot.IRL` — left sensor
- `bot.IRR` — right sensor

### Checking for Obstacles

```python
left_clear = bot.IRL.is_clear()
right_clear = bot.IRR.is_clear()
```

The `is_clear()` method returns `True` if the sensor does not detect an obstacle, and `False` if the sensor is triggered.

### Usage Example

```python
while bot.IRL.is_clear() and bot.IRR.is_clear():
    delay(10)  # A short pause between checks

bot.stop()  # Stop when either sensor is triggered
```

---

## Delay Function

The `delay()` function is used to pause between actions. It accepts the delay duration in milliseconds.

```python
delay(1000)  # Pause for 1 second
```

---

## Example Program

```python
from alphabot2pi import Alphabot, delay

bot = Alphabot()

# move straight ahead
bot.start(30)
delay(1000)
bot.stop()
delay(500)

# turn left
bot.rotate(-30)
delay(500)
bot.stop()
```



