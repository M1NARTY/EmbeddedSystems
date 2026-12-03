from gpiozero import MotionSensor, PWMLED

PIR_PIN = 17   # 11번 핀
LED_PIN = 18   # 12번 핀

pir = MotionSensor(PIR_PIN)
led = PWMLED(LED_PIN)

def start(on_event=None):
    def moved():
        led.pulse(fade_in_time=2, fade_out_time=0, n=1, background=False)
        led.value = 1
        if on_event:
            on_event("motion")

    def quiet():
        led.off()
        if on_event:
            on_event("no_motion")

    pir.when_motion = moved
    pir.when_no_motion = quiet

# 이 파일만 따로 실행할 때 테스트용
if __name__ == "__main__":
    from signal import pause
    start(lambda e: print(e))
    print("READY")
    pause()
