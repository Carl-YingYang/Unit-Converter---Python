import customtkinter as ctk

# --- CONFIGURATION ---
ctk.set_appearance_mode("light")
ctk.set_default_color_theme("blue")

# --- GLOBAL VARIABLES ---
current_mode = "distance"

# --- FUNCTIONS ---


def toggle_mode():
    global current_mode

    if current_mode == "distance":
        current_mode = "temp"
        lbl_input_unit.configure(text="CELSIUS")
        lbl_output_unit.configure(text="FAHRENHEIT")

        # Change color to Blue
        frame_top.configure(fg_color="#3B8ED0")
        entry_top.configure(fg_color="#3B8ED0")

    else:
        current_mode = "distance"
        lbl_input_unit.configure(text="KILOMETERS")
        lbl_output_unit.configure(text="MILES")

        # Change color back to Red
        frame_top.configure(fg_color="#FA5252")
        entry_top.configure(fg_color="#FA5252")

    # Re-calculate immediately
    calculate_conversion()


def calculate_conversion(event=None):
    try:
        input_str = entry_top.get()

        if input_str == "":
            label_result.configure(text="0.00")
            return

        val = float(input_str)
        result = 0.0

        if current_mode == "distance":
            result = val * 0.621371
        elif current_mode == "temp":
            result = (val * 9/5) + 32

        label_result.configure(text=f"{result:.2f}")

    except ValueError:
        label_result.configure(text="---")


# --- UI CONSTRUCTION ---
root = ctk.CTk()
root.title("Unit Converter Pro")
root.geometry("350x600")
root.resizable(False, False)
# THIS IS THE FIX: Set the root background to match the top/bottom frames
# or just rely on the button's transparent bg.

font_huge = ("Arial", 50, "bold")
font_label = ("Arial", 16, "bold")

# === TOP HALF ===
frame_top = ctk.CTkFrame(root, fg_color="#FA5252", corner_radius=0)
frame_top.place(relx=0, rely=0, relwidth=1, relheight=0.5)

lbl_input_unit = ctk.CTkLabel(
    frame_top, text="KILOMETERS", font=font_label, text_color="white")
lbl_input_unit.pack(pady=(60, 10))

entry_top = ctk.CTkEntry(
    frame_top,
    justify="center",
    font=font_huge,
    fg_color="#FA5252",
    border_width=0,
    text_color="white",
    placeholder_text="0",
    placeholder_text_color="#ffcccc"
)
entry_top.pack(pady=10)
entry_top.bind("<KeyRelease>", calculate_conversion)

lbl_hint = ctk.CTkLabel(
    frame_top, text="Type to convert", text_color="#ffcccc")
lbl_hint.pack()


# === BOTTOM HALF ===
frame_bottom = ctk.CTkFrame(root, fg_color="#ffffff", corner_radius=0)
frame_bottom.place(relx=0, rely=0.5, relwidth=1, relheight=0.5)

lbl_output_unit = ctk.CTkLabel(
    frame_bottom, text="MILES", font=font_label, text_color="#555555")
lbl_output_unit.pack(pady=(60, 10))

label_result = ctk.CTkLabel(
    frame_bottom, text="0.00", font=font_huge, text_color="#333333")
label_result.pack(pady=10)


# === SWITCH BUTTON (FIXED) ===
btn_swap = ctk.CTkButton(
    root,
    text="⇅",
    width=60,
    height=60,
    corner_radius=30,
    fg_color="#333333",
    font=("Arial", 24),
    hover_color="#000000",
    bg_color="transparent",  # <--- ITO ANG SOLUSYON
    command=toggle_mode
)
btn_swap.place(relx=0.5, rely=0.5, anchor="center")

root.mainloop()
