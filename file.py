import tkinter as tk
import random
import math

window = tk.Tk()
window.title("Spark Into 2027!")
window.resizable(False, False)

canvas = tk.Canvas(window, width=500, height=600,
                   bg="#0b1026", highlightthickness=0)
canvas.pack()

# ---------- Moon ----------
canvas.create_oval(400, 50, 460, 110, fill="#fff3c4", outline="")
canvas.create_oval(410, 65, 420, 75, fill="#c4b580", outline="")
canvas.create_oval(420, 75, 450, 105, fill="#d9cc98", outline="")
canvas.create_oval(430, 57, 445, 72, fill="#d9cc98", outline="")

# ---------- Catcher and score ----------
catcher = canvas.create_line(190, 560, 310, 560, width=20,
                             capstyle="round", fill="#c1121f")
scoreText = canvas.create_text(20, 20, anchor="nw", text="Score: 0",
                               fill="white", font=("Helvetica", 18, "bold"))

# ---------- Game variables ----------
colors = ["#ff1f1f", "#ff8c00", "#ffe600", "#00f53d",
          "#00e5ff", "#2f6bff", "#c41fff"]
fireworks = []
frames = 0
flashTimer = 0
score = 0
highScore = 0
gameIsOver = False
leftHeld = False
rightHeld = False

# ---------- Controls ----------
def pressLeft(event):
    global leftHeld
    leftHeld = True

def releaseLeft(event):
    global leftHeld
    leftHeld = False

def pressRight(event):
    global rightHeld
    rightHeld = True

def releaseRight(event):
    global rightHeld
    rightHeld = False

# ---------- Fireworks ----------
def resetFirework(firework):
    firework["age"] = 0
    firework["caught"] = 0
    firework["centerX"] = random.randint(100, 400)
    firework["size"] = random.uniform(1, 2.4)
    color = random.choice(colors)
    for spark in firework["sparks"]:
        canvas.itemconfig(spark, fill=color, width=firework["size"] * 3,
                          state="normal")

def addFirework():
    sparks = []
    for i in range(24):
        sparks.append(canvas.create_line(0, 0, 0, 0, capstyle="round"))
    firework = {"sparks": sparks}
    resetFirework(firework)
    fireworks.append(firework)

def catchSpark(firework, spark, x, y):
    global flashTimer, score
    x1, y1, x2, y2 = canvas.coords(catcher)
    alreadyCaught = canvas.itemcget(spark, "state") == "hidden"

    if not alreadyCaught and x1 - 10 <= x <= x2 + 10 and 550 <= y <= 570:
        canvas.itemconfig(spark, state="hidden")
        canvas.itemconfig(catcher, fill="#ff3b30")
        flashTimer = 10
        score += 1
        firework["caught"] += 1
        canvas.itemconfig(scoreText, text=f"Score: {score}")

def updateFireworks():
    global frames
    frames += 1
    if frames % 475 == 0 and len(fireworks) < 4:
        addFirework()

    for firework in fireworks:
        firework["age"] += 1
        burst = min(firework["age"], 40) * firework["size"]
        falling = max(0, firework["age"] - 40)
        tail = min(falling, 30)
        for i, spark in enumerate(firework["sparks"]):
            angle = i * math.tau / 24
            x = firework["centerX"] + math.cos(angle) * burst
            y = 100 + math.sin(angle) * burst + falling * 4
            canvas.coords(spark, x, y, x, y - tail - 1)
            catchSpark(firework, spark, x, y)

        if falling * 4 > 620:
            if firework["caught"] < 12:
                endGame()
                return
            resetFirework(firework)

# ---------- Game over and restart ----------
def writeMessage(y, words, size, color="white"):
    canvas.create_text(250, y, text=words, fill=color, justify="center",
                       font=("Helvetica", size, "bold"), tags="gameOver")

def endGame():
    global gameIsOver, highScore
    gameIsOver = True
    highScore = max(highScore, score)
    canvas.itemconfig("all", state="hidden")

    writeMessage(180, "Game Over", 48, "#ff3b30")
    writeMessage(240, "Didn't catch enough sparks in time!", 18)
    writeMessage(310, f"Score: {score}\nHigh score: {highScore}", 22, "#ffe600")
    writeMessage(420, "← → move the paddle\nCatch half of every firework\n\n"
                      "Press ↑ to play again", 16)

def restartGame(event):
    global gameIsOver, score, frames, flashTimer
    if not gameIsOver:
        return
    canvas.delete("gameOver")
    for firework in fireworks:
        for spark in firework["sparks"]:
            canvas.delete(spark)
    fireworks.clear()
    score, frames, flashTimer = 0, 0, 0
    canvas.itemconfig("all", state="normal")
    canvas.itemconfig(scoreText, text="Score: 0")
    canvas.itemconfig(catcher, fill="#c1121f")
    canvas.coords(catcher, 190, 560, 310, 560)
    gameIsOver = False
    addFirework()

# ---------- Main loop ----------
def gameLoop():
    global flashTimer
    if not gameIsOver:
        if flashTimer > 0:
            flashTimer -= 1
            if flashTimer == 0:
                canvas.itemconfig(catcher, fill="#c1121f")

        x1, y1, x2, y2 = canvas.coords(catcher)
        if leftHeld and x1 >= 10:
            canvas.move(catcher, -6, 0)
        if rightHeld and x2 <= 490:
            canvas.move(catcher, 6, 0)

        updateFireworks()
    window.after(16, gameLoop)

window.bind("<KeyPress-Left>", pressLeft)
window.bind("<KeyRelease-Left>", releaseLeft)
window.bind("<KeyPress-Right>", pressRight)
window.bind("<KeyRelease-Right>", releaseRight)
window.bind("<Up>", restartGame)

addFirework()
gameLoop()
window.mainloop()
