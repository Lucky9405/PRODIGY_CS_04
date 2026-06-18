import tkinter as tk

logged_keys = ""

def key_pressed(event):
    global logged_keys

    key = event.keysym

    if key == "space":
        logged_keys += " "
    elif key == "Return":
        logged_keys += "\n"
    elif len(key) == 1:
        logged_keys += key

    text_box.delete("1.0", tk.END)
    text_box.insert(tk.END, logged_keys)


def save_log():
    with open("logs.txt", "w") as file:
        file.write(logged_keys)

    status_label.config(text="Logs saved successfully!")


root = tk.Tk()
root.title("Keystroke Logger")
root.geometry("600x400")

title = tk.Label(root, text="Safe Keystroke Logger", font=("Arial", 16))
title.pack(pady=10)

text_box = tk.Text(root, height=12, width=60)
text_box.pack(pady=10)

root.bind("<Key>", key_pressed)

save_button = tk.Button(root, text="Save Logs", command=save_log)
save_button.pack(pady=10)

status_label = tk.Label(root, text="")
status_label.pack()

root.mainloop()