import tkinter
import math

# ---- CONSTANTES DE UI ----
# Colores en formato hexadecimal
PINK = "#FFF2EB"
YELLOW = "#983F07"
RED = "#D22A29"
GREEN = "#42A75C"
BROWN = "#572D24"

# Fuente global que usarán varios labels
FONT_NAME = "Open Sans"

# Duración de sesiones (en minutos)
WORK_MINS = 25
SHORT_BREAK_MINS = 5
LONG_BREAK_MINS = 20

# ---- VARIABLES GLOBALES ----
reps = 0        # Cuenta cuántas sesiones han pasado (trabajo + descanso)
timer = None    # Guarda la referencia al temporizador para poder cancelarlo

# ---- CONFIGURACIÓN DE LA VENTANA ----
window = tkinter.Tk()
window.configure(bg=PINK)
window.title("Pomodoro App 🍅")
window.minsize(width=400, height=500)

# ---- TÍTULO PRINCIPAL ----
title_label = tkinter.Label(text="Pomodoro App")
title_label.config(text="Pomodoro App", fg=YELLOW, font=(FONT_NAME, 18, "bold"), bg=PINK)
title_label.place(relx=0.5, y=50, anchor="center")  # Centramos horizontalmente

# -------------------------------------------------------------------
# FUNCIÓN: COUNT_DOWN (Cuenta regresiva del temporizador)
# Recibe los minutos transformados a segundos desde start_timer()
# -------------------------------------------------------------------
def count_down(minutes):
    # Convertimos los segundos totales en minutos y segundos reales
    count_mins = math.floor(minutes / 60)
    count_secs = minutes % 60

    # Aseguramos que los segundos siempre tengan 2 dígitos (ej. 0 → "00", 7 → "07")
    if count_secs < 10:
        count_secs = f"0{count_secs}"

    # Actualizamos el texto del temporizador en pantalla
    timer_label.config(text=f"{count_mins}:{count_secs}")

    # Si aún hay tiempo → llamamos a esta misma función dentro de 1 segundo
    if minutes > 0:
        global timer
        timer = window.after(1000, count_down, minutes - 1)
    else:
        # Cuando llega a cero, iniciamos el siguiente ciclo (trabajo → descanso → trabajo)
        start_timer()


# -------------------------------------------------------------------
# FUNCIÓN: START_TIMER (Define si toca trabajar o descansar)
# Maneja los ciclos usando la variable 'reps'
# -------------------------------------------------------------------
def start_timer():
    global reps
    reps += 1  # Cada vez que empieza un ciclo lo contamos

    # Convertimos minutos a segundos
    work_secs = WORK_MINS * 60
    short_break_secs = SHORT_BREAK_MINS * 60
    long_break_secs = LONG_BREAK_MINS * 60

    # Cada 8 sesiones → descanso largo
    if reps % 8 == 0:
        count_down(long_break_secs)
        title_label.config(fg=GREEN, text="Break Session")

    # En sesiones pares → descanso corto
    elif reps % 2 == 0:
        count_down(short_break_secs)
        title_label.config(fg=GREEN, text="Break Session")

    # En sesiones impares → toca trabajar
    else:
        count_down(work_secs)
        title_label.config(fg=RED, text="Work Session")

        # Dibujamos ✔ por cada sesión de trabajo completada
        mark = ""
        for _ in range(math.floor(reps / 2)):
            mark += "✓"

        checkmarks.config(text=mark)


# -------------------------------------------------------------------
# FUNCIÓN: RESET_TIMER (Reinicia todo a estado inicial)
# -------------------------------------------------------------------
def reset_timer():
    global reps
    window.after_cancel(timer)  # Cancelamos el temporizador activo
    title_label.config(text="Pomodoro App",fg=YELLOW)
    timer_label.config(text="00:00")
    checkmarks.config(text="")
    reps = 0  # Reseteamos el contador de ciclos


# ---- TIMER LABEL (texto grande en pantalla) ----
timer_label = tkinter.Label(text="00:00", fg=BROWN, font=(FONT_NAME, 35, "bold"), bg=PINK)
timer_label.place(relx=0.5, y=95, anchor="center")

# ---- CANVAS PARA MOSTRAR LA IMAGEN ----
canvas = tkinter.Canvas(width=360, height=360, bg=PINK, highlightthickness=0)
photo = tkinter.PhotoImage(file="resources/usagi.png")  # Imagen de la app
canvas.create_image(180, 180, image=photo)
canvas.place(relx=0.5, rely=0.65, anchor="center")

# ---- BOTÓN START ----
start_button = tkinter.Button(
    text="start",
    command=start_timer,
    font=("Open Sans", 12, "normal"),
    fg=GREEN,
    bg=PINK,
    bd=0,
    highlightthickness=0,
    padx=0,
    pady=0,
)
start_button.place(relx=0.15, y=170, anchor="center")

# ---- BOTÓN RESET ----
reset_button = tkinter.Button(
    text="reset",
    command=reset_timer,
    font=("Open Sans", 12, "normal"),
    fg=GREEN,
    bg=PINK,
    bd=0,
    highlightthickness=0,
    padx=0,
    pady=0,
)
reset_button.place(relx=0.85, y=170, anchor="center")

# ---- ETIQUETA PARA LAS CHECKMARKS ----
checkmarks = tkinter.Label(text="", font=(FONT_NAME, 12, "bold"), fg=GREEN, bg=PINK)
checkmarks.place(relx=0.5, y=130, anchor="center")

# ---- MANTENER LA VENTANA ABIERTA ----
window.mainloop()
