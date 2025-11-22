import tkinter as tk

def create_planet_buttons(parent_frame, planet_list, on_click_callback):
    """
    Creates and packs the planet selection buttons into the parent frame.
    """
    tk.Label(parent_frame, text="Select a Planet", font=("Helvetica", 14, "bold"), bg='lightgrey').pack(pady=10)

    for name, planet_id in planet_list:
        button = tk.Button(
            parent_frame, text=name,
            command=lambda p_id=planet_id: on_click_callback(p_id)
        )
        button.pack(fill='x', padx=10, pady=2)