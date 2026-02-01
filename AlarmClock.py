import tkinter as tk
from tkinter import messagebox
from datetime import datetime, timedelta
import time
import threading
import pygame
from PIL import Image, ImageTk

# Initialize pygame mixer
pygame.mixer.init()

# Global variables
snooze_minutes = 5  # Snooze duration in minutes
alarm_running = False
current_alarm_time = None
sound_path = r"C:\Users\lpp39\Downloads\alarm_sound.mp3"

# Function to play alarm continuously
def play_alarm_loop(sound_path):
    pygame.mixer.music.load(sound_path)
    pygame.mixer.music.play(-1)  # loop indefinitely

# Function to stop the alarm
def stop_alarm():
    global alarm_running
    pygame.mixer.music.stop()
    alarm_running = False
    snooze_button.place_forget()  # Hide snooze button
    messagebox.showinfo("Alarm Stopped", "Alarm stopped!")

# Function to snooze the alarm
def snooze_alarm():
    global current_alarm_time, alarm_running
    pygame.mixer.music.stop()
    alarm_running = False
    snooze_button.place_forget()  # Hide snooze button
    snooze_time = datetime.now() + timedelta(minutes=snooze_minutes)
    current_alarm_time = snooze_time.strftime("%I:%M:%S %p")
    messagebox.showinfo("Snoozed", f"Alarm snoozed for {snooze_minutes} minutes.")
    threading.Thread(target=alarm_thread, args=(current_alarm_time, sound_path), daemon=True).start()

# Function to check the alarm
def alarm_thread(alarm_time, sound_path):
    global alarm_running
    while True:
        current_time = datetime.now().strftime("%I:%M:%S %p")
        if current_time == alarm_time:
            alarm_running = True
            play_alarm_loop(sound_path)
            snooze_button.place(relx=0.72, rely=0.8, anchor="n")  # Show snooze button
            messagebox.showinfo("Alarm", "Time to Wake Up!")
            break
        time.sleep(1)

# Function to set the alarm
def set_alarm():
    global current_alarm_time
    current_alarm_time = f"{hour.get()}:{minute.get()}:{second.get()} {ampm.get()}"
    messagebox.showinfo("Alarm Set", f"Alarm set for {current_alarm_time}")
    threading.Thread(target=alarm_thread, args=(current_alarm_time, sound_path), daemon=True).start()

# Function to update the live clock display
def update_clock():
    current_time = datetime.now().strftime("%I:%M:%S %p")
    clock_label.config(text=current_time)
    clock_label.after(1000, update_clock)

# GUI setup
root = tk.Tk()
root.title("Alarm Clock")
root.geometry("800x400")

# Load and set full-screen background image
bg_image = Image.open(r"C:\Users\lpp39\Downloads\sun.jpeg")
bg_image = bg_image.resize((800, 400), Image.Resampling.LANCZOS)
bg_photo = ImageTk.PhotoImage(bg_image)

bg_label = tk.Label(root, image=bg_photo)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

# Load and display clock image on top of background
img = Image.open(r"C:\Users\lpp39\Downloads\cock.png")
img = img.resize((140, 140), Image.Resampling.LANCZOS)
clock_image = ImageTk.PhotoImage(img)
img_label = tk.Label(root, image=clock_image)
img_label.place(relx=0.15, rely=0.15, anchor="n")

# Live clock display
clock_label = tk.Label(root, font=("Helvetica", 40), fg="#ff4500")
clock_label.place(relx=0.5, rely=0.2, anchor="n")
update_clock()

# Time selectors
hour = tk.StringVar()
minute = tk.StringVar()
second = tk.StringVar()
ampm = tk.StringVar(value="AM")

hours = tk.Spinbox(root, from_=1, to=12, textvariable=hour, width=5, format="%02.0f", font=("Helvetica", 15), bg="white")
hours.place(relx=0.35, rely=0.55, anchor="n")
minutes = tk.Spinbox(root, from_=0, to=59, textvariable=minute, width=5, format="%02.0f", font=("Helvetica", 15), bg="white")
minutes.place(relx=0.45, rely=0.55, anchor="n")
seconds = tk.Spinbox(root, from_=0, to=59, textvariable=second, width=5, format="%02.0f", font=("Helvetica", 15), bg="white")
seconds.place(relx=0.55, rely=0.55, anchor="n")
ampm_menu = tk.OptionMenu(root, ampm, "AM", "PM")
ampm_menu.config(width=5, font=("Helvetica", 12))
ampm_menu.place(relx=0.65, rely=0.55, anchor="n")

# Set alarm button
set_button = tk.Button(root, text="Set Alarm", command=set_alarm, font=("Helvetica", 15), bg="#32cd32", fg="white")
set_button.place(relx=0.28, rely=0.8, anchor="n")

# Stop alarm button
stop_button = tk.Button(root, text="Stop Alarm", command=stop_alarm, font=("Helvetica", 15), bg="#ff0000", fg="white")
stop_button.place(relx=0.5, rely=0.8, anchor="n")

# Snooze button (hidden by default)
snooze_button = tk.Button(root, text="Snooze", command=snooze_alarm, font=("Helvetica", 15), bg="#ff8c00", fg="white")
snooze_button.place_forget()

root.mainloop()
