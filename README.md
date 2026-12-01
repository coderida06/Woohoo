# Woohoo

WooHoo is a small Python project that brings a simple stick figure to life through individually generated images. Instead of creating a conventional video or GIF, it generates a sequence of separate frames and displays them one after another to create a flipbook-style animation.

The project explores the relationship between image generation, sequential display and simple animation using Python.


Features:

Frame Generation: Generates individual stick-figure images using Python.

Adjustable Movement: Change the angle difference between frames to control the smoothness of the arm movement.

Flipbook Animation: Displays generated images sequentially to create the appearance of continuous movement.

Image Storage: Automatically creates a folder named stickmanwoohoo_frames and saves the generated PNG images inside it.

Generation Statistics: Displays the number of frames generated and the time taken to generate them.

Customisable Display: Adjust the frame display duration to control animation speed.



How It Works:

WooHoo uses a simple mathematical approach to calculate the position of the stick figure's arms. The program generates a series of images, with each image representing a slightly different position of the arms. These images are then displayed sequentially, creating the illusion of movement, similar to a traditional flipbook. A smaller angle difference produces more individual frames, making the movement appear smoother.


Technologies used:
Python
Pillow
Tkinter
OS
Time
Math

Installation:

Clone this repository:

git clone https://github.com/YOUR-USERNAME/WooHoo.git

Navigate to the project folder:

cd stickmotion

Install the required library:

pip install Pillow

Run the program:

python main.py
