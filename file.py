import tkinter as tk
import random
import math

window = tk.Tk()
window.title("Spark Into 2027!")
window.resizable(False, False)
window.configure(bg="#0b1026")

canvas = tk.Canvas(window, width=360, height=480,
                   bg="#0b1026", highlightthickness=0)
canvas.pack()

# ---------- Moon ----------
canvas.create_oval(295, 35, 339, 79, fill="#fff3c4", outline="")
canvas.create_oval(302, 46, 310, 53, fill="#c4b580", outline="")
canvas.create_oval(310, 53, 332, 75, fill="#d9cc98", outline="")
canvas.create_oval(317, 40, 328, 51, fill="#d9cc98", outline="")

# ---------- Catcher and score ----------
catcher = canvas.create_line(140, 450, 235, 450, width=16,
                             capstyle="round", fill="#c1121f")
scoreText = canvas.create_text(12, 12, anchor="nw", text="Score: 0",
                               fill="white", font=("Helvetica", 14, "bold"))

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
    firework["centerX"] = random.randint(75, 285)
    firework["size"] = random.uniform(0.8, 1.7)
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

    if not alreadyCaught and x1 - 8 <= x <= x2 + 8 and 440 <= y <= 460:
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
        tail = min(falling, 24)
        for i, spark in enumerate(firework["sparks"]):
            angle = i * math.tau / 24
            x = firework["centerX"] + math.cos(angle) * burst
            y = 80 + math.sin(angle) * burst + falling * 3.2
            canvas.coords(spark, x, y, x, y - tail - 1)
            catchSpark(firework, spark, x, y)

        if falling * 3.2 > 500:
            if firework["caught"] < 12:
                endGame()
                return
            resetFirework(firework)

# ---------- Game over and restart ----------
def writeMessage(y, words, size, color="white"):
    canvas.create_text(180, y, text=words, fill=color, justify="center", width=340,
                       font=("Helvetica", size, "bold"), tags="gameOver")

def endGame():
    global gameIsOver, highScore
    gameIsOver = True
    highScore = max(highScore, score)
    canvas.itemconfig("all", state="hidden")

    writeMessage(130, "Game Over", 32, "#ff3b30")
    writeMessage(185, "Didn't catch enough sparks in time!", 13)
    writeMessage(245, f"Score: {score}\nHigh score: {highScore}", 16, "#ffe600")
    writeMessage(340, "← → move the paddle\nCatch half of every firework\n\n"
                      "Press ↑ to play again", 12)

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
    canvas.coords(catcher, 140, 450, 220, 450)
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
        if leftHeld and x1 >= 8:
            canvas.move(catcher, -5, 0)
        if rightHeld and x2 <= 352:
            canvas.move(catcher, 5, 0)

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
