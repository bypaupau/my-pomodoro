import tkinter
import math

# ---- CONSTANTES DE UI ----
PINK = "#FFF2EB"
YELLOW = "#983F07"
RED = "#D22A29"
GREEN = "#42A75C"
BROWN = "#572D24"
FONT_NAME = "Open Sans"

# Duración de sesiones (en minutos)
WORK_MINS = 25
SHORT_BREAK_MINS = 5
LONG_BREAK_MINS = 20


class PomodoroApp:
    def __init__(self):
        # estado de la app
        self.reps = 0
        self.timer = None

        # configuracion de la pantalla
        self.window = tkinter.Tk()
        self.window.configure(bg=PINK)
        self.window.title("Pomodoro App 🍅")
        self.window.minsize(width=400, height=500)

        # label del titulo
        self.title_label = tkinter.Label(text="Pomodoro App")
        self.title_label.config(text="Pomodoro App", fg=YELLOW, font=(FONT_NAME, 18, "bold"), bg=PINK)
        self.title_label.place(relx=0.5, y=50, anchor="center")

        # label del temporizador
        self.timer_label = tkinter.Label(text="00:00", fg=BROWN, font=(FONT_NAME, 35, "bold"), bg=PINK)
        self.timer_label.place(relx=0.5, y=95, anchor="center")

        # canvas con la imagen
        self.canvas = tkinter.Canvas(width=360, height=360, bg=PINK, highlightthickness=0)
        self.photo = tkinter.PhotoImage(file="resources/usagi.png")
        self.canvas.create_image(180, 180, image=self.photo)
        self.canvas.place(relx=0.5, rely=0.65, anchor="center")

        # boton start
        self.start_button = tkinter.Button(
            text="start", command=self.start_timer, font=("Open Sans", 12, "normal"),
            fg=GREEN, bg=PINK, bd=0, highlightthickness=0, padx=0, pady=0
        )
        self.start_button.place(relx=0.15, y=170, anchor="center")

        # boton reset
        self.reset_button = tkinter.Button(
            text="reset", command=self.reset_timer, font=("Open Sans", 12, "normal"),
            fg=GREEN, bg=PINK, bd=0, highlightthickness=0, padx=0, pady=0
        )
        self.reset_button.place(relx=0.85, y=170, anchor="center")

        # vistos de completado
        self.checkmarks = tkinter.Label(text="", font=(FONT_NAME, 12, "bold"), fg=GREEN, bg=PINK)
        self.checkmarks.place(relx=0.5, y=130, anchor="center")


    # ----------------------------------------------------
    # metodos pomodoro
    # ----------------------------------------------------
    def start_timer(self):
        self.reps += 1

        work_secs = WORK_MINS * 60
        short_break_secs = SHORT_BREAK_MINS * 60
        long_break_secs = LONG_BREAK_MINS * 60

        if self.reps % 8 == 0:
            self.count_down(long_break_secs)
            self.title_label.config(text="Break Session", fg=GREEN)

        elif self.reps % 2 == 0:
            self.count_down(short_break_secs)
            self.title_label.config(text="Break Session", fg=GREEN)

        else:
            self.count_down(work_secs)
            self.title_label.config(text="Work Session", fg=RED)


    # ----------------------------------------------------
    # temporizador: cuenta regresiva
    # ----------------------------------------------------
    def count_down(self, seconds):
        minutes = math.floor(seconds / 60)
        secs = seconds % 60

        if secs < 10:
            secs = f"0{secs}"

        self.timer_label.config(text=f"{minutes}:{secs}")

        if seconds > 0:
            self.timer = self.window.after(1000, self.count_down, seconds - 1)
        else:
            self.start_timer()

            # Actualizamos ✔ después de una sesión de trabajo completada
            marks = ""
            for _ in range(math.floor(self.reps / 2)):
                marks += "✓"
            self.checkmarks.config(text=marks)


    # ----------------------------------------------------
    # reiniciar la app
    # ----------------------------------------------------
    def reset_timer(self):
        if self.timer:
            self.window.after_cancel(self.timer)

        self.reps = 0
        self.timer_label.config(text="00:00")
        self.title_label.config(text="Pomodoro App", fg=YELLOW)
        self.checkmarks.config(text="")

    # ----------------------------------------------------
    # inicia la app
    # ----------------------------------------------------
    def run(self):
        self.window.mainloop()

