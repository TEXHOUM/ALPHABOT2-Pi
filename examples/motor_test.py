from alphabot2pi import Alphabot
from time import sleep

bot = Alphabot()

print("go forward")
bot.go(20)
sleep(1)
bot.stop()
sleep(1)

print("go backward")
bot.go(-20)
sleep(1)
bot.stop()
sleep(1)

print("turn right")
bot.rotate(-20)
sleep(1)
bot.stop()
sleep(1)

print("turn left")
bot.rotate(20)
sleep(1)
bot.stop()
sleep(1)

bot.close()
