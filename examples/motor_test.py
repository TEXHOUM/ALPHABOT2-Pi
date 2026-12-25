from alphabot2pi import Alphabot, delay

bot = Alphabot()

print("go forward")
bot.start(20)
delay(1000)
bot.stop()
delay(1000)

print("go backward")
bot.start(-20)
delay(1000)
bot.stop()
delay(1000)

print("turn right")
bot.rotate(-20)
delay(1000)
bot.stop()
delay(1000)

print("turn left")
bot.rotate(20)
delay(1000)
bot.stop()
delay(1000)

bot.close()
