from tkinter import *
import math
# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
reps = 0
timer = None

# ---------------------------- TIMER RESET ------------------------------- # 
def timer_reset():
    global timer
    global reps
    window.after_cancel(timer)
    reps = 0
    timer_label.config(text="Timer", fg=GREEN)
    tick_label.config(text="", fg=PINK)
    canvas.itemconfig(timer_text, text=f"00:00")

# ---------------------------- TIMER MECHANISM ------------------------------- # 
def start_timer():
    global reps
    reps += 1
    work_seconds = WORK_MIN * 60
    short_break_seconds = SHORT_BREAK_MIN * 60
    long_break_seconds = LONG_BREAK_MIN * 60
    if reps % 9 == 0:
        count_down(long_break_seconds)
        timer_label.config(text=f"Break", fg=GREEN)
        reps = 0
    elif reps % 2 == 0:
        count_down(short_break_seconds)
        timer_label.config(text=f"Break", fg=RED)
    elif reps % 2 != 0:
        count_down(work_seconds)
        timer_label.config(text=f"Work", fg=PINK)


# ---------------------------- COUNTDOWN MECHANISM ------------------------------- # 
def count_down(count):
    count_min = math.floor(count / 60)
    if count_min < 10:
        count_min =f"0{count_min}"
    count_sec = count % 60
    if count_sec < 10:
        count_sec =f"0{count_sec}"
    canvas.itemconfig(timer_text, text=f"{count_min}:{count_sec}")
    if count > 0:
        global timer
        timer = window.after(1000, count_down, count-1)
    elif count == 0:
        start_timer()
        mark = ""
        work_session = math.floor(reps / 2)
        for _ in range(work_session):
            mark = mark + "✔"
        tick_label.config(text=mark, fg=GREEN)


# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Promodoro")
window.configure(background=YELLOW)
window.config(padx=100, pady=50)


canvas = Canvas(width=200, height=224, background=YELLOW, highlightthickness=0)
tomato = PhotoImage(file="tomato.png")
canvas.create_image(100, 112, image=tomato)
timer_text = canvas.create_text(100,130,text="00:00",fill="white",font=(FONT_NAME,35,"bold"))
canvas.grid(row=1,column=1)



timer_label = Label(text="Timer", font=(FONT_NAME, 35,"normal"),fg=GREEN, background=YELLOW)
timer_label.grid(row=0,column=1)

start_button = Button(text="Start", font=(FONT_NAME, 15,"normal"), command=start_timer)
start_button.grid(row=2,column=0)

reset_button = Button(text="Reset", font=(FONT_NAME, 15,"normal"), command=timer_reset)
reset_button.grid(row=2,column=2)

tick_label = Label( font=(FONT_NAME, 25,"normal"), bg=YELLOW, fg=PINK)
tick_label.grid(row=3,column=1)

window.mainloop()