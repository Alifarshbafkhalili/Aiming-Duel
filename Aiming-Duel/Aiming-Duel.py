# -*- coding: utf-8 -*-
"""
=====================================================================
 Aiming Duel — Two-Player Shooting Competition
 A gamified educational mini-game
 An ATLAS FBG Accelerator Production
 Author: Alireza Madadi
 Email:  alifarshbafkhalili@gmail.com
 Version: 0.1.0
 License: MIT (see LICENSE file)
=====================================================================
 REQUIREMENTS:
     Python 3.8+
     Standard library only: turtle, random, math, time
     Linux users may need: sudo apt install python3-tk

 CONTROLS (for the active player):
     A / D  or  Left / Right  -> Adjust aiming angle
     W / S                    -> Decrease / increase shot power
     Space                    -> Shoot
     H                        -> Show / hide help
     Esc                      -> Quit

 SCORING:
     Bullseye (center) = 10, rings = 7, 5, 3, 1
     Each player gets 3 shots per turn.

 SECURITY NOTES:
     - No network access, no external code execution, no eval/exec.
     - Player names are truncated to 18 characters and never stored.
     - No data is written to disk.

 COPYRIGHT:
     Copyright (c) 2025 Ali Farshbaf Khalili — ATLAS FBG Accelerator
     All rights reserved. Contact: alifarshbafkhalili@gmail.com
=====================================================================
"""

import turtle
import random
import math
import time

# ============================================================
# Configuration
# ============================================================
WIDTH, HEIGHT = 1100, 760
ROUND_SECONDS = 90
TARGET_COUNT = 5
AIM_STEP = 2
POWER_STEP = 2
MIN_POWER, MAX_POWER = 12, 30
GRAVITY = 0.22
TURN_SHOTS = 3

SKY_TOP = (0.38, 0.68, 0.94)
SKY_BOTTOM = (0.78, 0.91, 1.0)
PLAYER_COLORS = {1: "#E5484D", 2: "#2878D0"}
TARGET_COLORS = ["#FFF7D6", "#252525", "#2878D0", "#E5484D", "#F6C445"]
TARGET_DIAMETERS = [92, 72, 52, 32, 14]
TARGET_RADII = [d / 2 for d in TARGET_DIAMETERS]
TARGET_BOUNDS_X = (-120, 170)
TARGET_BOUNDS_Y = (-5, 215)

# ============================================================
# Screen setup
# ============================================================
screen = turtle.Screen()
screen.title("Aiming Duel — ATLAS FBG")
screen.setup(WIDTH, HEIGHT)
screen.bgcolor("#B8E1FF")
screen.tracer(0)
screen.colormode(1.0)

# ============================================================
# Drawing helpers
# ============================================================
def make_pen():
    """Create a hidden, fast turtle pen."""
    p = turtle.Turtle(visible=False)
    p.speed(0)
    p.penup()
    return p


def rect(p, x, y, w, h, fill, outline=None, width=2):
    """Draw a filled rectangle."""
    p.penup()
    p.goto(x, y)
    p.setheading(0)
    p.color(outline or fill, fill)
    p.pensize(width)
    p.pendown()
    p.begin_fill()
    for _ in range(2):
        p.forward(w)
        p.right(90)
        p.forward(h)
        p.right(90)
    p.end_fill()
    p.penup()


def write_center(p, x, y, text, color="#142238", size=14, bold=False):
    """Write centered text."""
    p.penup()
    p.goto(x, y)
    p.color(color)
    style = "bold" if bold else "normal"
    p.write(text, align="center", font=("Arial", size, style))


def write_left(p, x, y, text, color="#142238", size=12, bold=False):
    """Write left-aligned text."""
    p.penup()
    p.goto(x, y)
    p.color(color)
    style = "bold" if bold else "normal"
    p.write(text, align="left", font=("Arial", size, style))


# ============================================================
# Background
# ============================================================
bg = make_pen()

# Sky gradient
for i in range(36):
    y = 370 - i * 11
    r = i / 35
    col = (SKY_TOP[0] * (1 - r) + SKY_BOTTOM[0] * r,
           SKY_TOP[1] * (1 - r) + SKY_BOTTOM[1] * r,
           SKY_TOP[2] * (1 - r) + SKY_BOTTOM[2] * r)
    bg.color(col)
    bg.goto(-550, y)
    bg.setheading(0)
    bg.pensize(12)
    bg.pendown()
    bg.forward(1100)
    bg.penup()

# Sun and clouds
bg.goto(420, 270); bg.dot(100, "#FFF1B8")
bg.goto(420, 270); bg.dot(76, "#FFD76A")
for cx, cy, scale in [(-350, 245, 1.0), (-40, 285, 0.8), (220, 225, 0.7)]:
    for dx, dy, d in [(-28, 0, 42), (0, 12, 55), (30, 0, 42), (8, -10, 48)]:
        bg.goto(cx + dx * scale, cy + dy * scale)
        bg.dot(d * scale, "white")

# Mountains
bg.goto(-560, -145)
bg.color("#7795B2", "#7795B2")
bg.begin_fill()
for pt in [(-560, -145), (-420, -15), (-320, -145), (-170, 20), (-40, -145),
           (100, -35), (230, -145), (365, 10), (500, -145), (560, -100),
           (560, -190), (-560, -190)]:
    bg.goto(pt)
bg.end_fill()

# Grass
rect(bg, -560, -150, 1120, 245, "#3D8C55", "#2B6D43", 2)
rect(bg, -560, -150, 1120, 12, "#80B95C", "#80B95C", 1)

# ============================================================
# UI / effect pens
# ============================================================
ui = make_pen()
effects = make_pen()
message_pen = make_pen()
help_pen = make_pen()

# ============================================================
# Player name input
# ============================================================
def ask_name(prompt, default):
    """Ask the player for a name; truncate to 18 chars."""
    name = screen.textinput("Start Game", prompt)
    if name is None or not name.strip():
        return default
    return name.strip()[:18]


screen.update()
name1 = ask_name("Enter Player 1's name:", "Player 1")
name2 = ask_name("Enter Player 2's name:", "Player 2")

# ============================================================
# Game state
# ============================================================
players = {
    1: {"name": name1, "x": -485, "y": -105, "angle": 28, "power": 23,
        "score": 0, "hits": 0, "shots": 0, "turn_shots": 0,
        "color": PLAYER_COLORS[1]},
    2: {"name": name2, "x": 485, "y": -105, "angle": 152, "power": 23,
        "score": 0, "hits": 0, "shots": 0, "turn_shots": 0,
        "color": PLAYER_COLORS[2]},
}
active_player = 1
game_over = False
help_visible = True
shot_in_progress = False
turn_message = f"Turn: {players[1]['name']}"
start_time = time.time()
arrows = []
targets = []

# ============================================================
# Draw shooters
# ============================================================
player_pens = {}


def draw_player(pid):
    """Draw a player character with aiming line."""
    p = players[pid]
    t = player_pens.get(pid)
    if t is None:
        t = make_pen()
        player_pens[pid] = t
    t.clear()

    # Shadow and body
    t.goto(p["x"], p["y"] - 20); t.dot(36, "#253447")
    t.goto(p["x"], p["y"] + 10); t.dot(34, p["color"])
    t.goto(p["x"], p["y"] + 10); t.dot(23, "#F4C9A5")
    # Hat
    t.goto(p["x"], p["y"] + 23); t.dot(27, p["color"])
    # Arm / bow
    t.goto(p["x"], p["y"] + 5)
    t.setheading(p["angle"])
    t.pensize(7); t.pencolor("#6B4328")
    t.pendown(); t.forward(46); t.penup()

    # Dotted aiming line
    sx, sy = p["x"], p["y"] + 5
    dx = math.cos(math.radians(p["angle"]))
    dy = math.sin(math.radians(p["angle"]))
    t.pencolor(p["color"]); t.pensize(2)
    for k in range(1, 9):
        t.goto(sx + dx * k * 25, sy + dy * k * 25)
        t.dot(4, p["color"])


# ============================================================
# Targets
# ============================================================
for i in range(TARGET_COUNT):
    t = make_pen()
    targets.append({
        "pen": t,
        "x": random.randint(*TARGET_BOUNDS_X),
        "y": random.randint(*TARGET_BOUNDS_Y),
        "vx": random.choice([-1, 1]) * random.uniform(1.0, 2.1),
        "vy": random.choice([-1, 1]) * random.uniform(0.5, 1.1),
        "id": i + 1,
    })


def draw_target(target):
    """Draw a single target."""
    t = target["pen"]
    t.clear()
    x, y = target["x"], target["y"]
    t.goto(x, y); t.dot(106, "#DDE9F2")
    for color, d in zip(TARGET_COLORS, TARGET_DIAMETERS):
        t.goto(x, y); t.dot(d, color)
    t.goto(x, y - 62)
    t.color("#142238")
    t.write(str(target["id"]), align="center", font=("Arial", 10, "bold"))


# ============================================================
# UI drawing
# ============================================================
def draw_ui():
    """Draw the top bar, player cards, turn indicator, and bottom hint."""
    ui.clear()

    # Top bar
    rect(ui, -535, 350, 1070, 82, "#142238", "#142238", 1)
    write_center(ui, 0, 315, "Aiming Duel", "#FFFFFF", 23, True)
    write_center(ui, 0, 295, "ATLAS FBG", "#8FB8D8", 9, True)

    # Player cards
    for pid, x in [(1, -520), (2, 265)]:
        p = players[pid]
        active = pid == active_player
        fill = "#FFF4E8" if pid == 1 else "#EAF4FF"
        outline = p["color"] if active else "#D0D9E2"
        rect(ui, x, 285, 255, 100, fill, outline, 4 if active else 2)
        write_left(ui, x + 14, 253, p["name"], p["color"], 15, True)
        write_left(ui, x + 14, 225,
                   f"Score: {p['score']}   Hits: {p['hits']}/{p['shots']}",
                   "#142238", 11, True)
        write_left(ui, x + 14, 200,
                   f"Angle: {p['angle']}°   Power: {p['power']}",
                   "#43566B", 10)

    # Turn indicator
    rect(ui, -120, 265, 240, 60, "#FFFFFF", "#D3DDE6", 2)
    write_center(ui, 0, 225, "Current Turn", "#5A6B7C", 10, True)
    write_center(ui, 0, 199, players[active_player]["name"],
                 players[active_player]["color"], 14, True)

    # Bottom hint bar
    rect(ui, -535, -285, 1070, 95, "#F8FBFE", "#C9D7E4", 2)
    write_center(ui, 0, -315, turn_message, "#17324D", 12, True)
    write_center(ui, 0, -345,
                 "A/D or ←/→: Angle   |   W/S: Power   |   Space: Shoot   |   H: Help",
                 "#43566B", 10)


def draw_help():
    """Draw the help panel."""
    help_pen.clear()
    if not help_visible:
        return
    rect(help_pen, -220, 125, 440, 290, "#FFFFFF", "#2878D0", 3)
    write_center(help_pen, 0, 95, "Game Guide", "#17324D", 18, True)
    write_center(help_pen, 0, 55,
                 "1) Turn-based; each player gets 3 shots per turn.",
                 "#17324D", 11)
    write_center(help_pen, 0, 25,
                 "2) A/D or ←/→ adjusts the aiming angle.",
                 "#17324D", 11)
    write_center(help_pen, 0, -5,
                 "3) W decreases power, S increases power.",
                 "#17324D", 11)
    write_center(help_pen, 0, -35,
                 "4) Space shoots; arrows follow a gravity arc.",
                 "#17324D", 10)
    write_center(help_pen, 0, -65,
                 "5) Bullseye = 10 pts; rings = 7, 5, 3, 1.",
                 "#17324D", 11)
    write_center(help_pen, 0, -95,
                 "6) After a player uses all 3 shots, the turn passes.",
                 "#17324D", 10)
    write_center(help_pen, 0, -125,
                 "Press H to close help.", "#2878D0", 11, True)
    write_center(help_pen, 0, -155,
                 "ATLAS FBG — alifarshbafkhalili@gmail.com",
                 "#43566B", 9)


def redraw_all():
    """Redraw every dynamic element."""
    for pid in players:
        draw_player(pid)
    for target in targets:
        draw_target(target)
    draw_ui()
    draw_help()


# ============================================================
# Shooting physics
# ============================================================
def shoot():
    """Fire an arrow from the active player."""
    global shot_in_progress, turn_message
    if game_over or shot_in_progress:
        return
    p = players[active_player]
    angle = math.radians(p["angle"])
    sx, sy = p["x"], p["y"] + 5
    speed = p["power"]
    a = make_pen()
    a.shape("classic")
    a.shapesize(0.7, 1.4)
    a.color(p["color"])
    a.goto(sx, sy)
    a.setheading(p["angle"] if active_player == 1 else 180 - p["angle"])
    a.showturtle()
    vx = math.cos(angle) * speed
    vy = math.sin(angle) * speed
    arrows.append({"pen": a, "x": sx, "y": sy, "vx": vx, "vy": vy,
                   "pid": active_player, "age": 0})
    p["shots"] += 1
    p["turn_shots"] += 1
    shot_in_progress = True
    turn_message = f"{p['name']} shot! Follow the arrow..."
    redraw_all()


def score_at(x, y, target):
    """Return score for a hit at (x, y) on a target."""
    d = math.hypot(x - target["x"], y - target["y"])
    if d <= TARGET_RADII[4]:
        return 10
    if d <= TARGET_RADII[3]:
        return 7
    if d <= TARGET_RADII[2]:
        return 5
    if d <= TARGET_RADII[1]:
        return 3
    if d <= TARGET_RADII[0]:
        return 1
    return 0


def finish_turn(message):
    """Finish the current shot and switch turns if needed."""
    global active_player, shot_in_progress, turn_message
    shot_in_progress = False
    p = players[active_player]
    turn_message = message
    if p["turn_shots"] >= TURN_SHOTS:
        p["turn_shots"] = 0
        active_player = 2 if active_player == 1 else 1
        turn_message += f" | Now it's {players[active_player]['name']}'s turn"
    redraw_all()


def end_game():
    """Show the final result screen."""
    global game_over
    game_over = True
    ui.clear()
    help_pen.clear()
    message_pen.clear()
    rect(message_pen, -390, 210, 780, 420, "#FFFFFF", "#142238", 4)
    write_center(message_pen, 0, 155, "Final Result", "#142238", 26, True)
    p1, p2 = players[1], players[2]
    write_center(message_pen, 0, 95,
                 f"{p1['name']}  |  Score: {p1['score']}  |  Shots: {p1['shots']}  |  Hits: {p1['hits']}",
                 p1["color"], 16, True)
    write_center(message_pen, 0, 45,
                 f"{p2['name']}  |  Score: {p2['score']}  |  Shots: {p2['shots']}  |  Hits: {p2['hits']}",
                 p2["color"], 16, True)
    if p1["score"] > p2["score"]:
        winner = p1["name"]
    elif p2["score"] > p1["score"]:
        winner = p2["name"]
    else:
        winner = None
    result = "It's a tie!" if winner is None else f"Winner: {winner}"
    write_center(message_pen, 0, -25, result, "#218739", 22, True)
    write_center(message_pen, 0, -85, "Close the window to exit.",
                 "#43566B", 12)
    write_center(message_pen, 0, -120, "ATLAS FBG Accelerator",
                 "#2878D0", 12, True)
    write_center(message_pen, 0, -150, "alifarshbafkhalili@gmail.com",
                 "#43566B", 10)
    screen.update()


# ============================================================
# Game loop
# ============================================================
def animate():
    """Main animation tick."""
    global shot_in_progress
    if game_over:
        return

    # Move targets
    for target in targets:
        target["x"] += target["vx"]
        target["y"] += target["vy"]
        if target["x"] < TARGET_BOUNDS_X[0] or target["x"] > TARGET_BOUNDS_X[1]:
            target["vx"] *= -1
        if target["y"] < TARGET_BOUNDS_Y[0] or target["y"] > TARGET_BOUNDS_Y[1]:
            target["vy"] *= -1
        draw_target(target)

    # Update arrows
    if arrows:
        arrow = arrows[0]
        arrow["x"] += arrow["vx"] * 0.35
        arrow["y"] += arrow["vy"] * 0.35
        arrow["vy"] -= GRAVITY
        arrow["age"] += 1
        arrow["pen"].goto(arrow["x"], arrow["y"])
        hit = None
        points = 0
        for target in targets:
            gained = score_at(arrow["x"], arrow["y"], target)
            if gained > points:
                points, hit = gained, target
        if points > 0:
            p = players[arrow["pid"]]
            p["score"] += points
            p["hits"] += 1
            arrow["pen"].hideturtle()
            arrows.remove(arrow)
            finish_turn(f"{p['name']} hit target {hit['id']}: +{points} pts")
        elif (abs(arrow["x"]) > WIDTH / 2 or arrow["y"] < -170
              or arrow["age"] > 160):
            p = players[arrow["pid"]]
            arrow["pen"].hideturtle()
            arrows.remove(arrow)
            finish_turn(f"{p['name']} missed! Next shot...")
    else:
        shot_in_progress = False

    redraw_all()
    screen.update()
    screen.ontimer(animate, 25)


# ============================================================
# Controls
# ============================================================
def rotate_left():
    if game_over or shot_in_progress:
        return
    p = players[active_player]
    p["angle"] = (min(85, p["angle"] + AIM_STEP)
                  if active_player == 1
                  else max(95, p["angle"] - AIM_STEP))
    redraw_all()


def rotate_right():
    if game_over or shot_in_progress:
        return
    p = players[active_player]
    p["angle"] = (max(5, p["angle"] - AIM_STEP)
                  if active_player == 1
                  else min(175, p["angle"] + AIM_STEP))
    redraw_all()


def power_up():
    if game_over or shot_in_progress:
        return
    p = players[active_player]
    p["power"] = min(MAX_POWER, p["power"] + POWER_STEP)
    turn_message = f"Shot power: {p['power']}"
    redraw_all()


def power_down():
    if game_over or shot_in_progress:
        return
    p = players[active_player]
    p["power"] = max(MIN_POWER, p["power"] - POWER_STEP)
    redraw_all()


def toggle_help():
    global help_visible
    help_visible = not help_visible
    draw_help()
    screen.update()


def quit_game():
    screen.bye()


screen.listen()
screen.onkey(rotate_left, "a")
screen.onkey(rotate_right, "d")
screen.onkey(rotate_left, "Left")
screen.onkey(rotate_right, "Right")
screen.onkey(power_up, "s")
screen.onkey(power_down, "w")
screen.onkey(shoot, "space")
screen.onkey(toggle_help, "h")
screen.onkey(quit_game, "Escape")

# ============================================================
# Start
# ============================================================
redraw_all()
screen.update()
animate()
screen.mainloop()