# RP2040 Programmable USB Keyboard

![CircuitPython](https://img.shields.io/badge/CircuitPython-6F2DA8?style=for-the-badge&logo=python&logoColor=white)
![Hardware](https://img.shields.io/badge/RP2040-0078D4?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-In_Development-orange?style=for-the-badge)

A programmable USB HID keyboard built using the Waveshare
RP2040-One and CircuitPython.

---

## Hardware preview
<img width="300" alt="unnamed2" src="https://github.com/user-attachments/assets/5b228480-9c4f-46fe-bdc1-ae6bb6a7f67f" />


## Hardware

| Component | Description |
|---|---|
| Microcontroller | Waveshare RP2040-One |
| Development PC | Windows |

## Software

- CircuitPython
- Adafruit HID Library
- Thonny IDE

## Features

- USB keyboard emulation
- Programmable text input
- Custom keyboard shortcuts
- Configurable timing

## Project Structure

- code.py — Main keyboard program
- lib/ — CircuitPython libraries
- images/ — Hardware photographs
- docs/ — Development documentation

## Troubleshooting

### Library Import Errors
Resolved keyboard library import errors by checking
library compatibility and capitalization.

### Board Identification
Verified the correct microcontroller firmware using
the Thonny interactive console.

### Keyboard Testing
Successfully tested individual keyboard input
using a Windows text editor.

## Author

[MarkBuilds059](https://github.com/MarkBuilds059)



# 🛠️ Installation & Setup Guide

## Step 1 — Required Hardware

- Waveshare RP2040-One
- Computer with an available USB-A port
- Internet connection

## Step 2 — Download Required Software

| Software | Download |
|---|---|
| CircuitPython Firmware | [Download](https://circuitpython.org/board/waveshare_rp2040_one/) |
| Adafruit Library Bundle | [Download](https://circuitpython.org/libraries) |
| Thonny IDE | [Download](https://thonny.org/) |

## Step 3 — Install CircuitPython

1. Download the latest stable CircuitPython `.uf2` firmware
for the Waveshare RP2040-One.
2. Disconnect the board from your computer.
3. Press and hold the BOOT button.
4. Insert the board into your computer's USB port.
5. Release the BOOT button.
6. Open the drive labeled `RPI-RP2`.
7. Copy the downloaded `.uf2` file onto the drive.
8. Wait for the board to automatically restart.

A new drive named `CIRCUITPY` should appear.

## Step 4 — Install Required Libraries

1. Open the `CIRCUITPY` drive.
2. Open `boot_out.txt` to check your CircuitPython version.
3. Download the matching Adafruit CircuitPython library bundle.
4. Extract the downloaded ZIP file.
5. Open the extracted `lib` folder.
6. Locate the `adafruit_hid` folder.
7. Copy the entire `adafruit_hid` folder into the
`lib` directory on the CIRCUITPY drive.

Ensure the library bundle matches your CircuitPython
major version.

For example, CircuitPython 10.x requires the 10.x bundle.

## Step 5 — Configure Thonny

1. Install and open Thonny IDE.
2. Navigate to Tools → Options → Interpreter.
3. Select CircuitPython (generic), if available.
4. Select the appropriate USB serial port.
5. Click OK.
6. Click Stop/Restart Backend.

Verify the board using the interactive shell.

```python
import board
print(board.board_id)
```

The output should identify the Waveshare RP2040-One.

## Step 6 — Download the Project Code

1. Open this repository.
2. Locate `code.py`.
3. Download the raw Python file.
4. Review the code before running it.
5. Back up any existing files on your board.
6. Keep the downloaded file on your computer until
the configuration file is ready.

## Step 7 — Configure payload.txt

The `payload.txt` file stores the text instructions
used by compatible versions of the keyboard interpreter.
(For Rubber Ducky Scripts)
1. Open Notepad or another plain-text editor.
2. Create a new text file.
4. Set the filename to `payload.txt`.
5. Set Save as type to All Files.
6. Select UTF-8 encoding.
7. Save the file to the root of the CIRCUITPY drive.
8. Ensure the filename is not `payload.txt.txt`.
9. Paste Rubber Ducky Script into pyload.txt

### Basic Text Test

For interpreters supporting the commands below, this
example types a harmless message into an open text editor.

```text
REM Basic keyboard test
DELAY 1000
GUI r 
STRING notepad
DELAY 500
ENTER
DELAY 2000
STRING Hello from my RP2040-One!
ENTER
```

### Basic Command Reference

| Command | Function |
|---|---|
| REM | Adds a comment |
| DELAY | Waits a specified number of milliseconds |
| STRING | Types the specified text |
| ENTER | Presses the Enter key |
|GUI r | Open Run Dialouge |

Supported commands depend on the interpreter implemented
in `code.py`.

## Step 8 — Install the Project Code

1. Verify that `payload.txt` contains only the basic
text test.
2. Confirm that your version of `code.py` reads
`payload.txt`.
3. Copy `code.py` to the root of the CIRCUITPY drive.
4. Replace the existing `code.py` if prompted.

CircuitPython may automatically run the program after
files are saved. Be prepared for keyboard input.

## Step 9 — Verify File Structure

Your CIRCUITPY drive should contain the following files
and directories.

```text
CIRCUITPY/
├── code.py
├── payload.txt
├── boot_out.txt
└── lib/
└── adafruit_hid/
├── __init__.mpy
├── keyboard.mpy
├── keyboard_layout_us.mpy
├── keycode.mpy
└── ...
```

Additional library files are normal.

## Step 10 — Test the Keyboard

1. Review the programmed keyboard behavior.
2. Open a blank Notepad window.
3. Ensure the text editor is focused.
4. Restart the board using the RESET button.
5. Wait for the configured delay.

### Expected Output

```text
Hello from my RP2040-One!
```

If the expected message appears, the basic keyboard
test was successful.

---

## 🔧 Troubleshooting

| Problem | Solution |
|---|---|
| RPI-RP2 appears instead of CIRCUITPY | Install CircuitPython firmware |
| No drive appears | Check the USB connection |
| ImportError | Verify required libraries are installed |
| Incompatible .mpy file | Download the matching library bundle |
| Keyboard does not type | Check the code and HID configuration |
| Incorrect characters | Check the keyboard layout |
| Thonny cannot connect | Verify the interpreter and serial port |
| NameError | Check variable names and capitalization |
| FileNotFoundError | Verify the filename and file location |
| Script does not execute | Check the interpreter and configuration |
| payload.txt.txt | Enable file extensions and rename the file |

### Checking Library Installation

Open the Thonny interactive shell and enter:

```python
import adafruit_hid
print(dir(adafruit_hid))
```

If the library imports without an error, CircuitPython
can locate the installed package.

### Checking Board Identification

```python
import board
print(board.board_id)
```

### Checking Installed Files

```python
import os
print(os.listdir("/"))
```

---

## 📋 Development Progress

- [x] Install CircuitPython
- [x] Configure USB HID libraries
- [x] Establish keyboard communication
- [x] Successfully test individual keystrokes
- [x] Create GitHub repository
- [x] Add hardware photographs
- [x] Upload source code
- [x] Write installation documentation
- [ ] Complete scripting interpreter
- [ ] Verify all supported commands
- [ ] Add physical activation button
- [ ] Improve error handling

---

## 🧠 Development Challenges

### Library Import Errors

Resolved keyboard library import errors by checking
library compatibility, folder structure, and capitalization.

### Board Identification

Verified the correct microcontroller firmware using
the Thonny interactive console.

### Keyboard Communication

Successfully established USB HID communication and
tested individual keyboard input using a Windows text editor.

### Script Execution

Investigated configuration file handling, keyboard
initialization, and execution timing.

---

## 🔮 Future Improvements

- Physical activation button
- Additional keyboard layouts
- Improved error handling
- Custom enclosure
- LED status indicators
- Improved configuration management
- Additional documentation

---

## 📖 Additional Resources

- [CircuitPython Documentation](https://docs.circuitpython.org/)
- [Adafruit HID Library](https://github.com/adafruit/Adafruit_CircuitPython_HID)
- [CircuitPython Library Bundle](https://circuitpython.org/libraries)
- [Waveshare RP2040-One Wiki](https://www.waveshare.com/wiki/RP2040-One)
- [Thonny IDE](https://thonny.org/)

---

## ⚠️ Disclaimer

This project is intended for educational purposes,
embedded systems development, and authorized keyboard
automation.

Only use this device on computers you own or have
explicit permission to test.

Always review scripts before execution.

---

## 👤 Author

[MarkBuilds059](https://github.com/MarkBuilds059)

