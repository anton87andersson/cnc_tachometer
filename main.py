from machine import Pin, disable_irq, enable_irq
import time

sensor = Pin(1, Pin.IN, Pin.PULL_UP)

last_pulse = 0
period = 0
seen = False

def pulse_detected(pin):
    global last_pulse, period, seen

    now = time.ticks_us()

    if not seen:
        last_pulse = now
        seen = True
        return

    delta = time.ticks_diff(now, last_pulse)

    # Ignorera mycket korta falska pulser
    if delta >= 1500:
        period = delta
        last_pulse = now

sensor.irq(
    trigger=Pin.IRQ_FALLING,
    handler=pulse_detected,
    hard=True
)

print("E3CNC Tachometer V0.2")
print("---------------------")

while True:
    state = disable_irq()
    p = period
    last = last_pulse
    enable_irq(state)

    if p > 0 and time.ticks_diff(
        time.ticks_us(), last
    ) < 1000000:
        rpm = 60000000 / p
    else:
        rpm = 0

    print("Period: {:7d} us | RPM: {:8.1f}".format(
        p, rpm
    ))

    time.sleep_ms(250)
