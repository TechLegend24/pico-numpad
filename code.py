from machine import Pin
import time

# =============================
#  NUMPAD BUTTON PIN MAPPING
# =============================
# Physical layout:
#
#   1   2   3
#   4   5   6
#   7   8   9
#   0   .   enter
#

button_pins = {
    "1": Pin(26, Pin.IN, Pin.PULL_UP),
    "2": Pin(27, Pin.IN, Pin.PULL_UP),
    "3": Pin(28, Pin.IN, Pin.PULL_UP),

    "4": Pin(17, Pin.IN, Pin.PULL_UP),
    "5": Pin(16, Pin.IN, Pin.PULL_UP),
    "6": Pin(18, Pin.IN, Pin.PULL_UP),

    "7": Pin(2,  Pin.IN, Pin.PULL_UP),
    "8": Pin(3,  Pin.IN, Pin.PULL_UP),
    "9": Pin(4,  Pin.IN, Pin.PULL_UP),

    "0":     Pin(15, Pin.IN, Pin.PULL_UP),
    ".":     Pin(14, Pin.IN, Pin.PULL_UP),
    "enter": Pin(13, Pin.IN, Pin.PULL_UP),
}

# =============================
#      GET PRESSED KEY
# =============================

def get_key():
    """Returns the key pressed or None."""
    for key, pin in button_pins.items():
        if pin.value() == 0:  # active low
            return key
    return None

# =============================
#      MAIN LOOP EXAMPLE
# =============================

last_key = None
debounce_time = 0.15

print("Numpad ready...")

while True:
    key = get_key()

    if key and key != last_key:
        print("Pressed:", key)
        last_key = key
        time.sleep(debounce_time)

    if not key:
        last_key = None

    time.sleep(0.01)

