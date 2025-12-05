from pynput import keyboard

def on_press(key):
    try:
        print(f"Key pressed: {key.char}")
    except AttributeError:
        print(f"Special key pressed: {key}")

def on_release(key):
    # Stop listener if ESC key is released
    if key == keyboard.Key.esc:
        print("ESC pressed — exiting.")
        return False

print("Press any key... (Press ESC to stop)")

# Start the event loop
with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()
