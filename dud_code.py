#!/usr/bin/env python3
# auto_typist_with_pynput.py

import time
import threading
import sys

import pyautogui
from pynput import keyboard

# ————— CONFIG —————
DELAY_BEFORE_START = 3.0    # seconds to wait before typing
CHAR_INTERVAL      = 0.3    # seconds per character
LINE_PAUSE         = 0.3    # seconds after each line
QUIT_KEY           = 'q'    # key to press to quit

CODE_LINES = [
    'print("Hello, world!")',
    '',
    'for i in range(5):',
    '    print(f"Count:", i)',
    '',
    'def greet(name):',
    '    return f"Hi, {name}!"',
    '',
    'print(greet("Alice"))',
    '',
    '# --- end of snippet ---',
]

# flag to signal shutdown
stop_typing = False

def on_press(key):
    global stop_typing
    try:
        if key.char == QUIT_KEY:
            stop_typing = True
            # stop listener
            return False
    except AttributeError:
        pass  # special keys (ctrl, etc.) have no .char

def start_listener():
    # runs in its own thread, stops when on_press returns False
    with keyboard.Listener(on_press=on_press) as listener:
        listener.join()

def main():
    global stop_typing

    # start keyboard listener in background
    listener_thread = threading.Thread(target=start_listener, daemon=True)
    listener_thread.start()

    print(f"Position your cursor. Typing starts in {DELAY_BEFORE_START} seconds.")
    print(f"(Press '{QUIT_KEY}' at any time to stop.)")
    time.sleep(DELAY_BEFORE_START)

    # endless typing until stop_typing becomes True
    while not stop_typing:
        for line in CODE_LINES:
            if stop_typing:
                break
            pyautogui.write(line, interval=CHAR_INTERVAL)
            pyautogui.press('enter')
            time.sleep(LINE_PAUSE)

    print(f"\nDetected '{QUIT_KEY}'—exiting.")
    sys.exit(0)

if __name__ == "__main__":
    main()

#
# #!/usr/bin/env python3
# # file_writer_forever.py
#
# import os
# import time
#
# # ————— CONFIG —————
# TARGET_FILE        = os.path.expanduser("/Users/aaravsharma/PycharmProjects/SmartBin_AI/dud_file.py")
# DELAY_BEFORE_START = 3.0      # seconds to wait before first write
# CYCLE_INTERVAL     = 5.0      # seconds between each snippet write
# CODE_SNIPPET = [
#     'print("Hello, world!")',
#     '',
#     'for i in range(5):',
#     '    print(f"Count: {i}")',
#     '',
#     'def greet(name):',
#     '    return f"Hi, {name}!"',
#     '',
#     'print(greet("Alice"))',
#     '',
#     '# — end of snippet —\n',
# ]
#
# def ensure_file():
#     os.makedirs(os.path.dirname(TARGET_FILE), exist_ok=True)
#     # create file if not exist
#     open(TARGET_FILE, "a").close()
#
# def append_snippet():
#     with open(TARGET_FILE, "a") as f:
#         for line in CODE_SNIPPET:
#             f.write(line + "\n")
#         f.flush()
#
# def main():
#     ensure_file()
#     print(f"Waiting {DELAY_BEFORE_START} seconds before writing…")
#     time.sleep(DELAY_BEFORE_START)
#
#     while True:
#         append_snippet()
#         print(f"Appended snippet to {TARGET_FILE}. Next in {CYCLE_INTERVAL}s.")
#         time.sleep(CYCLE_INTERVAL)
#
# if __name__ == "__main__":
#     main()
