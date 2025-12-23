# 1. Import tkinter
import tkinter as tk


# 2. Function called when button is clicked
def fahrenheit_to_celsius():
    fahrenheit = float(ent_temperature.get())   # convert input to float
    celsius = (fahrenheit - 32) * 5 / 9
    celsius = round(celsius, 2)                  # round to 2 decimal places
    lbl_result.config(text=f"{celsius} \N{DEGREE CELSIUS}")


# 3. Create Tkinter window
window = tk.Tk()

# 4. Set window title
window.title("Temperature Converter")

# 5. Set fixed window size
window.resizable(width=False, height=False)

# 6. Create a frame for entry and label
frm_entry = tk.Frame(master=window)

# 7. Entry widget for Fahrenheit temperature
ent_temperature = tk.Entry(master=frm_entry, width=10)

# 8. Label for Fahrenheit degree symbol
lbl_temp = tk.Label(master=frm_entry, text="\N{DEGREE FAHRENHEIT}")

# 9. Arrange entry and label using grid
ent_temperature.grid(row=0, column=0, sticky="e")
lbl_temp.grid(row=0, column=1, sticky="w")

# 10. Button to convert temperature
btn_convert = tk.Button(
    master=window,
    text="\N{RIGHTWARDS BLACK ARROW}",
    command=fahrenheit_to_celsius
)

# 11. Label to display Celsius result
lbl_result = tk.Label(master=window, text="\N{DEGREE CELSIUS}")

# 12. Arrange frame, button, and result label
frm_entry.grid(row=0, column=0, padx=10)
btn_convert.grid(row=0, column=1, pady=10)
lbl_result.grid(row=0, column=2, padx=10)

# 13. Run the application
window.mainloop()
