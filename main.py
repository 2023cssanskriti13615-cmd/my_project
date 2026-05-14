import customtkinter as ctk  #make screen
import logging  
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")             #for tracing automation
logging.basicConfig(
    filename="logs/bot_logs.txt",
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)  #logging details of file

# Window setup
app = ctk.CTk()    #window knowledge
app.title("Central Bot Manager")
app.geometry("700x500")
main_frame = ctk.CTkFrame(
    app,
    corner_radius=15
)

main_frame.pack(
    pady=20,
    padx=20,
    fill="both",
    expand=True
)
# Bot Statistics
total_runs = 0
success_runs = 0
failed_runs = 0

# Title
title = ctk.CTkLabel(
    main_frame,
    text="CENTRALIZED AUTOMATION BOT MANAGER",
    font=("Arial", 26, "bold")
)
title.pack(pady=20)

# Status Label
status_label = ctk.CTkLabel(
    main_frame,
    text="System Status: Ready",
    font=("Arial", 16),
    text_color="lightgreen"
)
status_label.pack(pady=10)
# Statistics Labels
total_label = ctk.CTkLabel(
    main_frame,
    text="Total Runs: 0",
    font=("Arial", 14)
)

total_label.pack()

success_label = ctk.CTkLabel(
    main_frame,
    text="Successful Runs: 0",
    font=("Arial", 14)
)

success_label.pack()

failed_label = ctk.CTkLabel(
    main_frame,
    text="Failed Runs: 0",
    font=("Arial", 14)
)

failed_label.pack(pady=10)
calculation_entry = ctk.CTkEntry(
    main_frame,
    width=300,
    placeholder_text="Enter Calculation (Example: 45*12)"
)#input box

calculation_entry.pack(pady=10)

# Button Function
from bots.notepad_bot import run_notepad_bot  # we import particular file from bot folder
from bots.calculator_bot import run_calculator_bot
from bots.excel_bot import run_excel_bot
def add_log(message):

    log_box.insert("end", message + "\n")

    log_box.see("end")
def run_bot():
    global total_runs
    global success_runs
    global failed_runs

    try:

        status_label.configure(
            text="Bot Running...",
            text_color="yellow"
        )

        logging.info("Notepad Bot Started")

        add_log("Notepad Bot Started")

        run_notepad_bot()

        logging.info("Notepad Bot Completed")
        total_runs += 1
        success_runs += 1

        total_label.configure(
            text=f"Total Runs: {total_runs}"
        )

        success_label.configure(
            text=f"Successful Runs: {success_runs}"
        )
        add_log("Notepad Bot Completed")

        status_label.configure(
            text="Bot Completed Successfully",
            text_color="green"
        )

    except Exception as e:
        add_log(f"Notepad Bot Failed: {e}")

        logging.error(f"Notepad Bot Error: {e}")
        total_runs += 1
        failed_runs += 1

        total_label.configure(
            text=f"Total Runs: {total_runs}"
        )

        failed_label.configure(
            text=f"Failed Runs: {failed_runs}"
        )

        status_label.configure(
            text="Bot Failed",
            text_color="red"
        )  
def run_calculator():
    global total_runs
    global success_runs
    global failed_runs
    try:

        status_label.configure(
            text="Calculator Bot Running...",
            text_color="yellow"
        )

        logging.info("Calculator Bot Started")
       
        add_log("Calculator Bot Started")

        calculation = calculation_entry.get()

        run_calculator_bot(calculation)

        logging.info("Calculator Bot Completed")
        total_runs += 1
        success_runs += 1

        total_label.configure(
            text=f"Total Runs: {total_runs}"
        )

        success_label.configure(
            text=f"Successful Runs: {success_runs}"
        )
        add_log("Calculator Bot Completed")

        status_label.configure(
            text="Calculator Bot Completed",
            text_color="green"
        )

    except Exception as e:
        add_log(f"Calculator Bot Failed: {e}")

        logging.error(f"Calculator Bot Error: {e}")
        total_runs += 1
        failed_runs += 1

        total_label.configure(
            text=f"Total Runs: {total_runs}"
        )

        failed_label.configure(
            text=f"Failed Runs: {failed_runs}"
        )

        status_label.configure(
            text="Calculator Bot Failed",
            text_color="red"
        )
def run_excel():

    global total_runs
    global success_runs
    global failed_runs

    try:

        status_label.configure(
            text="Excel Bot Running...",
            text_color="yellow"
        )

        logging.info("Excel Bot Started")

        add_log("Excel Bot Started")

        run_excel_bot()

        logging.info("Excel Bot Completed")

        total_runs += 1
        success_runs += 1

        total_label.configure(
            text=f"Total Runs: {total_runs}"
        )

        success_label.configure(
            text=f"Successful Runs: {success_runs}"
        )

        add_log("Excel Bot Completed")

        status_label.configure(
            text="Excel Report Generated",
            text_color="green"
        )

    except Exception as e:

        add_log(f"Excel Bot Failed: {e}")

        logging.error(f"Excel Bot Error: {e}")

        total_runs += 1
        failed_runs += 1

        total_label.configure(
            text=f"Total Runs: {total_runs}"
        )

        failed_label.configure(
            text=f"Failed Runs: {failed_runs}"
        )

        status_label.configure(
            text="Excel Bot Failed",
            text_color="red"
        )
# Run Button
run_button = ctk.CTkButton(
    main_frame,
    text="Run Notepad Bot",
    command=run_bot,
    width=220,
    height=40,
    font=("Arial", 15, "bold"),
    corner_radius=10
)
run_button.pack(pady=20)  #button to run bot
calculator_button = ctk.CTkButton(
    main_frame,
    text="Run Calculator Bot",
    command=run_calculator,
    width=220,
    height=40,
    font=("Arial", 15, "bold"),
    corner_radius=10
)
calculator_button.pack(pady=20)
excel_button = ctk.CTkButton(
    main_frame,
    text="Run Excel Bot",
    command=run_excel,
    width=220,
    height=40,
    font=("Arial", 15, "bold"),
    corner_radius=10
)

excel_button.pack(pady=20)
# Live Log Box
log_box = ctk.CTkTextbox(
    main_frame,
    width=600,
    height=250
)

log_box.pack(pady=20)

# Run App
app.mainloop()   #keep window open for working 