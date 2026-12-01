from PIL import Image, ImageDraw, ImageTk
import tkinter as tk
import math
import os
import time

#Stickman - FLIPBOOK ENGINE

WIDTH = 400
HEIGHT = 450
ARM_LENGTH = 120

OUTPUT_FOLDER = "stickmanwoohoo_frames"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# Experiment settings
ANGLE_DIFFERENCE = 1
DISPLAY_DELAY = 50

# Performance measurements
frame_number = 0
generation_time = 0
display_start = 0



# GENERATE ONE STICKMAN IMAGE
def generate_stickman(angle, filename):

    image = Image.new("RGB", (WIDTH, HEIGHT), "white")
    draw = ImageDraw.Draw(image)

    center_x = WIDTH // 2
    head_y = 75
    shoulder_y = 175
    hip_y = 310

    # Head
    draw.ellipse(
        (center_x - 30, head_y - 30,
         center_x + 30, head_y + 30),
        outline="black",
        width=5
    )

    # Body
    draw.line(
        (center_x, head_y + 30,
         center_x, hip_y),
        fill="black",
        width=5
    )

    # Arms
    rad = math.radians(angle)

    left_x = center_x - ARM_LENGTH * math.cos(rad)
    left_y = shoulder_y + ARM_LENGTH * math.sin(rad)

    right_x = center_x + ARM_LENGTH * math.cos(rad)
    right_y = shoulder_y + ARM_LENGTH * math.sin(rad)

    draw.line(
        (center_x, shoulder_y, left_x, left_y),
        fill="black",
        width=5
    )

    draw.line(
        (center_x, shoulder_y, right_x, right_y),
        fill="black",
        width=5
    )

    # Legs
    draw.line(
        (center_x, hip_y, center_x - 80, 420),
        fill="black",
        width=5
    )

    draw.line(
        (center_x, hip_y, center_x + 80, 420),
        fill="black",
        width=5
    )

    image.save(filename)

    return image



# DISPLAY AND GENERATE FRAMES

def generate_next_frame():

    global frame_number, generation_time

    if frame_number >= len(angles):

        total_time = time.perf_counter() - display_start

        result_label.config(
            text=f"COMPLETED!\n"
                 f"Frames generated: {frame_number}\n"
                 f"Generation time: {generation_time:.4f} seconds\n"
                 f"Total time: {total_time:.2f} seconds"
        )

        return

    angle = angles[frame_number]

    start = time.perf_counter()

    filename = os.path.join(
        OUTPUT_FOLDER,
        f"frame_{frame_number:03d}.png"
    )

    image = generate_stickman(angle, filename)

    generation_time += time.perf_counter() - start

    # Display current frame
    photo = ImageTk.PhotoImage(image)

    image_label.config(image=photo)
    image_label.image = photo

    status_label.config(
        text=f"Frame: {frame_number + 1}/{len(angles)}"
             f"     Arm angle: {angle} degrees"
    )

    frame_number += 1

    # Schedule next frame
    root.after(DISPLAY_DELAY, generate_next_frame)



# START EXPERIMENT

def start_experiment():

    global angles, frame_number
    global generation_time, display_start

    frame_number = 0
    generation_time = 0

    angles = list(range(-90, 91, ANGLE_DIFFERENCE))

    result_label.config(text="Generating frames...")
    display_start = time.perf_counter()

    generate_next_frame()


# TKINTER WINDOW
root = tk.Tk()

root.title("Woohoo - Flipbook Engine")
root.geometry("650x650")
root.configure(bg="#111116")

title = tk.Label(
    root,
    text="WooHoo",
    font=("Arial", 24, "bold"),
    bg="#eeeeee"
)
title.pack(pady=15)

image_label = tk.Label(root, bg="white")
image_label.pack(pady=10)

status_label = tk.Label(
    root,
    text="Ready",
    font=("Arial", 12),
    bg="#eeeeee"
)
status_label.pack(pady=10)

result_label = tk.Label(
    root,
    text="",
    font=("Arial", 11),
    bg="#eeeeee"
)
result_label.pack(pady=10)

start_button = tk.Button(
    root,
    text="START FLIPBOOK",
    bg="#B69AFF",
    font=("Arial", 13, "bold"),
    command=start_experiment
)
start_button.pack(pady=10)

root.mainloop()

