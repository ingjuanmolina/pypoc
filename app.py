import tkinter as tk
from tkinter import ttk
import requests
import threading
from planets import planet_list
from api_service import get_planet_details
from ui_factory import create_planet_buttons

# Create the main application window
app = tk.Tk()
app.title("SWAPI Planet Viewer")
app.geometry("800x600")

# --- Main Layout Frames ---
left_frame = tk.Frame(app, width=200, bg='lightgrey')
left_frame.pack(side='left', fill='y', padx=(5,0), pady=5)
left_frame.pack_propagate(False) # Prevents the frame from shrinking to fit its content

right_frame = tk.Frame(app)
right_frame.pack(side='right', fill='both', expand=True, padx=5, pady=5)

# --- Image Display Setup ---
image_frame = tk.Frame(right_frame, height=250)
image_frame.pack(fill='x')
image_label = tk.Label(image_frame)
image_label.pack(pady=10)

# --- Table (Treeview) Setup ---
tree_frame = tk.Frame(right_frame)
tree_frame.pack(fill='both', expand=True)
tree = ttk.Treeview(tree_frame, columns=('Attribute', 'Value'), show='headings')
tree.heading('Attribute', text='Attribute')
tree.heading('Value', text='Value')
tree.column('Attribute', width=150)
tree.pack(fill='both', expand=True)

# --- Spinner Setup ---
spinner_label = ttk.Label(right_frame, text="", font=("Helvetica", 14))
spinner_animation_id = None
spinner_chars = ["|", "/", "-", "\\"]

def _animate_spinner(index=0):
    """Cycles through spinner characters to create an animation."""
    global spinner_animation_id
    spinner_label.config(text=spinner_chars[index])
    next_index = (index + 1) % len(spinner_chars)
    spinner_animation_id = app.after(100, _animate_spinner, next_index)

def start_spinner():
    """Hides the tree, shows the spinner, and starts the animation."""
    image_frame.pack_forget()
    tree_frame.pack_forget()
    spinner_label.pack(pady=100)
    _animate_spinner()

def stop_spinner():
    """Stops the animation, hides the spinner, and shows the tree."""
    if spinner_animation_id:
        app.after_cancel(spinner_animation_id)
    spinner_label.pack_forget()
    image_frame.pack(fill='x')
    tree_frame.pack(fill='both', expand=True)


# --- Menu Functions ---
def fetch_planet_data(planet_id):
    """Fetches planet data in a separate thread to avoid blocking the GUI."""
    # Clear previous data and show loading message
    for i in tree.get_children():
        tree.delete(i)
    
    start_spinner()
    
    # Run the network request in a new thread
    thread = threading.Thread(target=_fetch_and_display, args=(planet_id,))
    thread.start()

def _fetch_and_display(planet_id):
    """The actual network request and UI update logic."""
    api_url = f"https://swapi.dev/api/planets/{planet_id}/?format=json"
    try:
        data, planet_image = get_planet_details(planet_id)

        def update_ui_success():
            stop_spinner()
            image_label.config(image=planet_image)
            image_label.image = planet_image # Keep a reference!

            # Populate the table with data from the API
            for key, value in data.items():
                tree.insert("", "end", values=(key, str(value)))

        app.after(0, update_ui_success)

    except requests.exceptions.RequestException as e:
        def update_ui_error():
            stop_spinner()
            tree.insert("", "end", values=("Error", str(e)))
        app.after(0, update_ui_error)

# Create a menu bar
menubar = tk.Menu(app)

# Create a "File" menu
file_menu = tk.Menu(menubar, tearoff=0)
file_menu.add_command(label="Exit", command=app.destroy)
menubar.add_cascade(label="File", menu=file_menu)

# --- Planet Buttons ---
create_planet_buttons(left_frame, planet_list, fetch_planet_data)

# Configure the window to use the menu bar
app.config(menu=menubar)

# Start the tkinter event loop
app.mainloop()
