import tkinter as tk
from tkinter import ttk, messagebox
import heapq

# ---------- GRAPH DATA ----------
graph = {
    'Hostel': {'Library': 300, 'Canteen': 200},
    'Library': {'Hostel': 300, 'Block A': 150, 'Office': 400},
    'Block A': {'Library': 150, 'Block B': 200, 'Canteen': 250},
    'Block B': {'Block A': 200, 'Auditorium': 350},
    'Canteen': {'Hostel': 200, 'Block A': 250, 'Auditorium': 400},
    'Auditorium': {'Canteen': 400, 'Block B': 350, 'Office': 300},
    'Office': {'Library': 400, 'Auditorium': 300}
}

# ---------- DIJKSTRA ----------
def dijkstra(graph, start, end):
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    queue = [(0, start)]
    path = {node: [] for node in graph}
    path[start] = [start]

    while queue:
        dist, node = heapq.heappop(queue)
        if node == end:
            break
        for neighbor, weight in graph[node].items():
            new_dist = dist + weight
            if new_dist < distances[neighbor]:
                distances[neighbor] = new_dist
                path[neighbor] = path[node] + [neighbor]
                heapq.heappush(queue, (new_dist, neighbor))
    return distances[end], path[end]


# ---------- MAIN WINDOW ----------
root = tk.Tk()
root.title("Campus Navigator - Dijkstra’s Algorithm")
root.state('zoomed')  # Fullscreen

# ---------- GRADIENT BACKGROUND ----------
canvas = tk.Canvas(root, highlightthickness=0)
canvas.pack(fill="both", expand=True)

# Smooth gradient (bright orange → dark grey)
width = root.winfo_screenwidth()
height = root.winfo_screenheight()

for i in range(height):
    r = 255 - int(i * (255 - 44) / height)   # from 255 → 44
    g = 140 - int(i * (140 - 62) / height)   # from 140 → 62
    b = 0 + int(i * (50 - 0) / height)       # from 0 → 50
    color = f'#{r:02x}{g:02x}{b:02x}'
    canvas.create_line(0, i, width, i, fill=color)

# ---------- FONTS ----------
FONT_TITLE = ("Segoe UI Semibold", 38, "bold")
FONT_TEXT = ("Poppins", 20, "bold")

# ---------- WELCOME FRAME ----------
welcome_frame = tk.Frame(root, highlightthickness=0)
welcome_frame.place(relx=0.5, rely=0.5, anchor="center")

title = tk.Label(
    welcome_frame,
    text="🧭 Welcome to Campus Navigator",
    font=FONT_TITLE,
    
    fg="red"
)
title.pack(pady=40)

start_label = tk.Label(
    welcome_frame,
    text="Select Starting Point:",
    font=FONT_TEXT,
    
    fg="green"
)
start_label.pack(pady=10)

# Combo Box Style
style = ttk.Style()
style.configure("TCombobox", padding=10, font=("Poppins", 16))
start_var = tk.StringVar()
start_menu = ttk.Combobox(
    welcome_frame,
    textvariable=start_var,
    values=list(graph.keys()),
    font=("Poppins", 16),
    width=20
)
start_menu.pack(pady=10)

end_label = tk.Label(
    welcome_frame,
    text="Select Destination:",
    font=FONT_TEXT,
    
    fg="green"
)
end_label.pack(pady=10)

end_var = tk.StringVar()
end_menu = ttk.Combobox(
    welcome_frame,
    textvariable=end_var,
    values=list(graph.keys()),
    font=("Poppins", 16),
    width=20
)
end_menu.pack(pady=10)


# ---------- SHOW RESULT ----------
def show_result():
    start = start_var.get()
    end = end_var.get()
    if not start or not end:
        messagebox.showwarning("Input Error", "Please select both start and destination.")
        return
    distance, path = dijkstra(graph, start, end)
    show_result_page(start, end, path, distance)


start_button = tk.Button(
    welcome_frame,
    text="Find Shortest Path",
    font=FONT_TEXT,
    bg="orange",
    fg="black",
    relief="raised",
    activebackground="#FF5500",
    padx=40,
    pady=15,
    command=show_result
)
start_button.pack(pady=50)


# ---------- RESULT PAGE ----------
def show_result_page(start, end, path, distance):
    welcome_frame.place_forget()

    result_frame = tk.Frame(root)
    result_frame.place(relx=0.5, rely=0.5, anchor="center")

    result_title = tk.Label(
        result_frame,
        text="🏃 Shortest Path Result",
        font=FONT_TITLE,
        
        
    )
    result_title.pack(pady=40)

    path_label = tk.Label(
        result_frame,
        text=f"Path: {' → '.join(path)}",
        font=("Poppins", 22, "bold"),
        
       
    )
    path_label.pack(pady=20)

    distance_label = tk.Label(
        result_frame,
        text=f"Total Distance: {distance} meters",
        font=("Poppins", 22, "bold")
        
        
    )
    distance_label.pack(pady=20)

    back_button = tk.Button(
        result_frame,
        text="🏠 Go Back",
        font=FONT_TEXT,
        bg="#FF5500",
        fg="white",
        relief="raised",
        padx=30,
        pady=10,
        command=lambda: (result_frame.place_forget(), welcome_frame.place(relx=0.5, rely=0.5, anchor="center"))
    )
    back_button.pack(pady=50)


root.mainloop()
