import tkinter as tk
from tkinter import messagebox
import sqlite3
from PIL import Image, ImageTk

# Initialize the database
def init_db():
    conn = sqlite3.connect('camera_app.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS users (username TEXT, password TEXT)''')
    conn.commit()
    conn.close()

# Register a new user
def register_user(username, password):
    conn = sqlite3.connect('camera_app.db')
    c = conn.cursor()
    c.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
    conn.commit()
    conn.close()

# Check user credentials for login
def check_login(username, password):
    conn = sqlite3.connect('camera_app.db')
    c = conn.cursor()
    c.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
    result = c.fetchone()
    conn.close()
    return result

# Login procedure
def login():
    username = username_entry.get()
    password = password_entry.get()
    
    if check_login(username, password):
        messagebox.showinfo("Login", "Login successful!")
        camera_window()
    else:
        messagebox.showerror("Login", "Invalid username or password!")

# Register procedure
def register():
    username = username_entry.get()
    password = password_entry.get()
    
    if username and password:
        register_user(username, password)
        messagebox.showinfo("Register", "Registration successful!")
    else:
        messagebox.showerror("Register", "Please fill out both fields.")

# Simulate the camera window
def camera_window():
    camera_win = tk.Toplevel(root)
    camera_win.title("Digital Camera Interface")

    # Example: Display an image (as a placeholder for camera feed)
    image = Image.open("example_photo.jpg")  # Replace with actual camera feed
    image = image.resize((400, 300), Image.ANTIALIAS)
    img = ImageTk.PhotoImage(image)
    img_label = tk.Label(camera_win, image=img)
    img_label.image = img
    img_label.pack()

    # Exit button
    exit_button = tk.Button(camera_win, text="Exit", command=camera_win.destroy)
    exit_button.pack()

# Set up the main application window
root = tk.Tk()
root.title("Digital Camera Login")

# Username and password entry fields
username_label = tk.Label(root, text="Username:")
username_label.pack()
username_entry = tk.Entry(root)
username_entry.pack()

password_label = tk.Label(root, text="Password:")
password_label.pack()
password_entry = tk.Entry(root, show="*")
password_entry.pack()

# Login and Register buttons
login_button = tk.Button(root, text="Login", command=login)
login_button.pack()

register_button = tk.Button(root, text="Register", command=register)
register_button.pack()

# Initialize the database
init_db()

# Start the GUI event loop
root.mainloop()
