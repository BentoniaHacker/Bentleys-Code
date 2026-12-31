import tkinter as tk

window = tk.Tk()
window.title("EtchySketchy v1.0")
window.geometry("900x900")

fill = "lightgray"
color = "black"
size = 7

x = 450
y = 450
prevX = 450
prevY = 450
winX = window.winfo_x()
winY = window.winfo_y()
step = 5
keysHeld = set()
shakeLockBool = tk.BooleanVar(value=True)
ready = False

bgColors = ["lightgray", "white", "#fffde7", "#e3f2fd", "#f3e5f5", "#e8f5e9", "#1a1a1a", "#000033"]
penColors = ["black", "#1a1aff", "#ff0000", "#00aa00", "#ff6600", "#9900cc", "#ffffff", "#888888"]

toolbar = tk.Frame(window, bg="#C0281A")
toolbar.pack(side="top", fill="x")

canvas = tk.Canvas(window, bg=fill)
canvas.pack(fill="both", expand=True)

shakeLock = tk.Checkbutton(toolbar, text="Shake Lock", variable=shakeLockBool, bg="#C0281A")
shakeLock.pack(side="left")

bgSwitch = tk.Frame(toolbar)
bgSwitch.pack(side="left")

bgText = tk.Label(bgSwitch, text="|  Fill Color", fg="white", bg="#C0281A")
bgText.pack(side="left")

for c in bgColors:
    lbl = tk.Label(bgSwitch, text="●", fg=c, bg="#C0281A", width=2, height=1)
    lbl.bind("<Button-1>", lambda e, c=c: setBg(c))
    lbl.pack(side="left")

penSwitch = tk.Frame(toolbar)
penSwitch.pack(side="left")

penText = tk.Label(penSwitch, text="|  Pen Color", fg="white", bg="#C0281A")
penText.pack(side="left")

for c in penColors:
    lbl = tk.Label(penSwitch, text="●", fg=c, bg="#C0281A", width=2, height=1)
    lbl.bind("<Button-1>", lambda e, c=c: setPen(c))
    lbl.pack(side="left")
    
def draw():
    global x, y, step, keysHeld, color, size, prevX, prevY
    if "Left" in keysHeld:
        x -= step
    if "Right" in keysHeld:
        x += step
    if "Up" in keysHeld:
        y -= step
    if "Down" in keysHeld:
        y += step
    if keysHeld:
        canvas.create_line(prevX, prevY, x, y, width=size, fill=color)
        prevX = x
        prevY = y

def keyPress(event):
    keysHeld.add(event.keysym)

def keyRelease(event):
    keysHeld.discard(event.keysym)

def drawLoop():
    draw()
    window.after(16, drawLoop)

def windowMove(event):
    global winX, winY, color, size, fill, x, y, prevX, prevY
    if winX != window.winfo_x() and shakeLockBool.get() == False and ready:
        canvas.delete("all")
        color = "black"
        fill = "lightgray"
        canvas.config(bg=fill)
        size = 7
        winX = window.winfo_x()
        winY = window.winfo_y()
        x = 450
        y = 450
        prevX = 450
        prevY = 450
    if winY != window.winfo_y() and shakeLockBool.get() == False and ready:
        canvas.delete("all")
        color = "black"
        fill = "lightgray"
        canvas.config(bg=fill)
        size = 7
        winX = window.winfo_x()
        winY = window.winfo_y()
        x = 450
        y = 450
        prevX = 450
        prevY = 450

def setBg(newFill):
    global fill
    fill = newFill
    canvas.config(bg=fill)

def setPen(newColor):
    global color
    color = newColor

window.bind("<KeyPress>", keyPress)
window.bind("<KeyRelease>", keyRelease)
window.bind("<Configure>", windowMove)

drawLoop()
window.after(500, lambda: globals().__setitem__("ready", True))
window.mainloop()
