from gpiozero import PWMLED
from time import sleep

led = PWMLED(18)

led.on()
sleep(2)
led.off()
sleep(1)
led.pulse(fade_in_time=2, fade_out_time=2, n=2, background=False)
