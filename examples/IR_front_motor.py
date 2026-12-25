from alphabot2pi import Alphabot, delay

bot = Alphabot()

while True:
    bot.start(20)
    while bot.IRL.is_clear() and bot.IRR.is_clear():
        pass
    bot.stop()
    delay(1000)
    bot.rotate(15)
    delay(500)
    bot.stop()
    delay(1000)