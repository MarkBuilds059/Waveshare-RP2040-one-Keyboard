
import time
import usb_hid
from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keyboard_layout_us import KeyboardLayoutUS
from adafruit_hid.keycode import Keycode

keyboard = Keyboard(usb_hid.devices)
layout = KeyboardLayoutUS(keyboard)

default_delay = 0
previous = None

keys = {
    "ENTER": Keycode.ENTER,
    "TAB": Keycode.TAB,
    "SPACE": Keycode.SPACE,
    "BACKSPACE": Keycode.BACKSPACE,
    "DELETE": Keycode.DELETE,
    "UP": Keycode.UP_ARROW,
    "DOWN": Keycode.DOWN_ARROW,
    "LEFT": Keycode.LEFT_ARROW,
    "RIGHT": Keycode.RIGHT_ARROW,
    "UPARROW": Keycode.UP_ARROW,
    "DOWNARROW": Keycode.DOWN_ARROW,
    "LEFTARROW": Keycode.LEFT_ARROW,
    "RIGHTARROW": Keycode.RIGHT_ARROW,
    "HOME": Keycode.HOME,
    "END": Keycode.END,
    "PAGEUP": Keycode.PAGE_UP,
    "PAGEDOWN": Keycode.PAGE_DOWN,
}

shortcuts = {
    "CTRL": (Keycode.CONTROL),
    "CTRL C": (Keycode.CONTROL, Keycode.C),
    "CTRL Z": (Keycode.CONTROL, Keycode.Z),
    "CTRL Y": (Keycode.CONTROL, Keycode.Y),
    "SHIFT": (Keycode.SHIFT),
    "SHIFT RIGHT": (Keycode.SHIFT, Keycode.RIGHT_ARROW),
    "SHIFT HOME": (Keycode.SHIFT, Keycode.HOME),
    "SHIFT END": (Keycode.SHIFT, Keycode.END),
    "GUI R": (Keycode.GUI, Keycode.R),
}

def execute(line):
    global default_delay

    command = line.upper()

    if command.startswith("STRING "):
        layout.write(line[7:])

    elif command.startswith("STRINGLN "):
        layout.write(line[9:])
        keyboard.send(Keycode.ENTER)

    elif command.startswith("DELAY "):
        delay = int(line.split()[1])
        time.sleep(max(0, min(delay, 60000)) / 1000)

    elif command.startswith(("DEFAULT_DELAY ", "DEFAULTDELAY ")):
        delay = int(line.split()[1])
        default_delay = max(0, min(delay, 10000)) / 1000

    elif command in keys:
        keyboard.send(keys[command])

    elif command in shortcuts:
        keyboard.send(*shortcuts[command])

    else:
        raise ValueError("Unsupported command: " + line)

    time.sleep(default_delay)

print("USB text automation ready")
print("Starting in 10 seconds...")

time.sleep(10)

try:
    with open("/payload.txt", "r") as file:
        for number, raw_line in enumerate(file, 1):
            line = raw_line.rstrip("\r\n")
            command = line.upper()

            if not line.strip():
                continue

            if command == "REM" or command.startswith("REM "):
                continue

            print("Line", number, ":", line)

            if command.startswith("REPEAT "):
                count = int(line.split()[1])
                if previous is not None:
                    for _ in range(max(0, min(count, 20))):
                        execute(previous)
            else:
                execute(line)
                previous = line

    print("Script completed!")

except Exception as error:
    print("Script error:", error)

finally:
    keyboard.release_all()
