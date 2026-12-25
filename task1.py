import customtkinter as ctk
import tkinter as tk
import random

responses = {
    "Classic": ["Yes, definitely!", "No chance",
                "Ask again later", "Without a doubt"],

    "Funny": ["Bestie, be serious!",
              "Not in this economy",
              "Delulu is not the solulu"],

    "Serious": ["Think it through",
                "It's possible", "Too soon to tell"],

    "Motivational": ["Make it happen!",
                     "You've got this!", "Trust yourself"]
}

dark = "#29232F"
lavender = "#D8C8F3"


def ask():
    question = entry.get().strip()

    if question.lower() == "quit":
        app.destroy()

    elif ask_button.cget("state") == "disabled":
        return

    elif not question:
        canvas.itemconfigure(answer, text="Ask something first!")

    else:
        reply = random.choice(responses[mood.get()])

        print("\n--- Oddly. | Magic 8-Ball ---")
        print("Question:", question)
        print("Mood:", mood.get())
        print("Answer:", reply)

        flip(reply)


def flip(reply):
    ask_button.configure(state="disabled")
    reset_button.configure(state="disabled")
    canvas.itemconfigure(answer, state="hidden")

    widths = [100, 85, 65, 40, 15, 3, 15, 40, 65, 85, 100]

    for i, w in enumerate(widths):
        app.after(i * 45, canvas.coords,
                  ball, 130-w, 15, 130+w, 215)

    app.after(495, reveal, reply)


def reveal(reply):
    canvas.itemconfigure(answer, text=reply, state="normal")
    ask_button.configure(state="normal")
    reset_button.configure(state="normal")


def reset():
    entry.delete(0, "end")
    canvas.itemconfigure(answer, text="✦\nCurious, huh?")


def select_mood(name):
    mood.set(name)
    for key in mood_buttons:
        mood_buttons[key].configure(
            border_width=3 if key == name else 0)


# Main window
ctk.set_appearance_mode("light")
app = ctk.CTk()
app.title("Oddly | Magic 8-Ball")
app.geometry("580x730")
app.minsize(540, 680)
app.configure(fg_color="#F3EDE1")

main = ctk.CTkFrame(app, fg_color="transparent")
main.pack(expand=True, padx=20, pady=10)


# Common label function
def label(parent, text, size, color, pady=0, bold=False):
    font = ("Arial", size, "bold" if bold else "normal")
    ctk.CTkLabel(parent, text=text, font=font,
                 text_color=color).pack(pady=pady)


# Heading
label(main, "Oddly.", 76, dark, bold=True)
label(main, "Surprisingly unpredictable.", 15,
      "#75668D", (0, 15))


# Mystery Ball
panel = ctk.CTkFrame(main, fg_color=lavender, corner_radius=25)
panel.pack(fill="x", pady=5)

canvas = tk.Canvas(panel, width=260, height=230,
                   bg=lavender, highlightthickness=0)
canvas.pack(pady=8)

ball = canvas.create_oval(30, 15, 230, 215,
                          fill=dark, outline="#9876C5", width=4)

answer = canvas.create_text(
    130, 115, text="✦\nCurious, huh?",
    fill=lavender, font=("Arial", 22, "bold"),
    width=145, justify="center")

label(panel, "A LITTLE TWIST OF RANDOMNESS",
      11, "#75668D", (0, 10), True)


# Mood buttons
label(main, "01 / Pick a vibe", 16, dark, (12, 5), True)

mood = tk.StringVar(value="Classic")
mood_buttons = {}

row = ctk.CTkFrame(main, fg_color="transparent")
row.pack()

colors = ["#D8C8F3", "#F4D4BC", "#CFDDF1", "#D8E6C5"]
icons = ["🎱", "🤡", "🧐", "⚡"]

for i, name in enumerate(responses):
    btn = ctk.CTkButton(
        row, text=icons[i] + "\n" + name,
        command=lambda n=name: select_mood(n),
        fg_color=colors[i], text_color=dark,
        hover_color="#C5AFE8", border_color=dark,
        width=115, height=65, corner_radius=15,
        font=("Arial", 13, "bold"))

    btn.pack(side="left", padx=4)
    mood_buttons[name] = btn

select_mood("Classic")


# Question input
label(main, "02 / Ask away", 16, dark, (12, 5), True)

entry = ctk.CTkEntry(main, height=45, corner_radius=15,
                     font=("Arial", 14),
                     placeholder_text="What's on your mind?")
entry.pack(fill="x", pady=5)
entry.bind("<Return>", lambda e: ask())


# Main button
ask_button = ctk.CTkButton(
    main, text="Let's Find Out  ✦", command=ask,
    width=340, height=55, corner_radius=28,
    fg_color=dark, hover_color="#51445F",
    font=("Arial", 20, "bold"))

ask_button.pack(pady=10)


# Reset and Quit
buttons = ctk.CTkFrame(main, fg_color="transparent")
buttons.pack(pady=5)

for name, action in [("↻ Reset", reset), ("Quit", app.destroy)]:
    btn = ctk.CTkButton(
        buttons, text=name, command=action,
        fg_color=lavender, text_color=dark,
        hover_color="#C5AFE8", height=35, corner_radius=15)

    btn.pack(side="left", padx=5)

    if name == "↻ Reset":
        reset_button = btn


# Footer
label(main, "Random answers. Zero guarantees.", 13, "#75668D", (5, 0))
label(main, "Developed by Sneha Gautam", 11, "#75668D")

app.mainloop()
