from alphabot2pi import Alphabot
from time import sleep

bot = Alphabot()

try:
    while True:
        print(
            f"Left: {bot.IRL.is_clear()} | "
            f"Right: {bot.IRR.is_clear()}"
        )
        sleep(0.1)

except KeyboardInterrupt:
    pass

finally:
    bot.close()