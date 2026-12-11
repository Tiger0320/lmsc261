
import customtkinter as ctk
import requests
import csv
from tkinter import filedialog, messagebox

ctk.set_appearance_mode("dark")
app = ctk.CTk()
app.title("DJ Playlist Manager")
app.geometry("950x680")
app.configure(fg_color="#11121A")

results, playlist = [], []

def search():
    global results
    try:
        q = search_entry.get().strip()
        if not q:
            messagebox.showwarning("Warning", "Enter a song or artist!")
            return
        status.configure(text="Searching...")
        r = requests.get("https://itunes.apple.com/search",
            params={"term": q, "entity": "song", "limit": limit.get()},
            timeout=15)
        r.raise_for_status()
        results = r.json()["results"]
        result_box.delete("1.0", "end")
        for i, t in enumerate(results):
            result_box.insert("end",
                f'{i+1}. {t["trackName"]}\n   {t["artistName"]}\n\n')
        status.configure(text=f"Found {len(results)} tracks")
    except requests.RequestException:
        messagebox.showerror("Error", "API connection failed!")
        status.configure(text="Connection failed")

def update():
    playlist_box.delete("1.0", "end")
    for i, t in enumerate(playlist):
        playlist_box.insert("end",
            f'{i+1}. {t["trackName"]} - {t["artistName"]}\n\n')
    count.configure(text=f"{len(playlist)} TRACKS")

def add():
    try:
        t = results[int(add_entry.get())-1]
        if t["trackId"] not in [x["trackId"] for x in playlist]:
            playlist.append(t)
            update()
            status.configure(text="Track added!")
        else:
            messagebox.showinfo("Info", "Already in playlist!")
    except (ValueError, IndexError):
        messagebox.showwarning("Warning", "Invalid song number!")

def remove():
    try:
        playlist.pop(int(remove_entry.get())-1)
        update()
        status.configure(text="Track removed!")
    except (ValueError, IndexError):
        messagebox.showwarning("Warning", "Invalid song number!")

def export():
    if not playlist:
        messagebox.showwarning("Warning", "Playlist is empty!")
        return
    path = filedialog.asksaveasfilename(defaultextension=".csv",
        filetypes=[("CSV Files", "*.csv")])
    if path:
        with open(path, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f)
            w.writerow(["Song", "Artist", "Album", "Genre"])
            for t in playlist:
                w.writerow([t.get("trackName"), t.get("artistName"),
                    t.get("collectionName"), t.get("primaryGenreName")])
        messagebox.showinfo("Success", "Playlist exported!")

# Header
header = ctk.CTkFrame(app, fg_color="transparent")
header.pack(fill="x", padx=30, pady=20)
ctk.CTkLabel(header, text="DJ PLAYLIST",
    font=("Arial", 28, "bold"), text_color="#FFFFFF").pack(side="left")
ctk.CTkLabel(header, text="MUSIC MANAGEMENT STUDIO",
    text_color="#9294A8").pack(side="right")

# Search section
search_frame = ctk.CTkFrame(app, fg_color="#202130", corner_radius=15)
search_frame.pack(fill="x", padx=30, pady=10)
search_entry = ctk.CTkEntry(search_frame,
    placeholder_text="Search artist or track...",
    height=42, border_color="#6555D9")
search_entry.pack(side="left", fill="x", expand=True, padx=15, pady=15)
limit = ctk.CTkOptionMenu(search_frame, values=["10", "20", "30"], width=75)
limit.pack(side="left", padx=5)
ctk.CTkButton(search_frame, text="SEARCH", command=search,
    fg_color="#6555D9", hover_color="#5141B8",
    height=42).pack(side="left", padx=15)

# Two-column layout
content = ctk.CTkFrame(app, fg_color="transparent")
content.pack(fill="both", expand=True, padx=30, pady=10)
content.grid_columnconfigure((0, 1), weight=1)
content.grid_rowconfigure(1, weight=1)

ctk.CTkLabel(content, text="SEARCH RESULTS",
    font=("Arial", 16, "bold")).grid(row=0, column=0, pady=10)
ctk.CTkLabel(content, text="MY PLAYLIST",
    font=("Arial", 16, "bold")).grid(row=0, column=1, pady=10)

result_box = ctk.CTkTextbox(content, fg_color="#202130",
    corner_radius=12, font=("Arial", 13))
result_box.grid(row=1, column=0, sticky="nsew", padx=7)

playlist_box = ctk.CTkTextbox(content, fg_color="#202130",
    corner_radius=12, font=("Arial", 13))
playlist_box.grid(row=1, column=1, sticky="nsew", padx=7)

# Controls
left = ctk.CTkFrame(content, fg_color="transparent")
left.grid(row=2, column=0, sticky="ew", padx=7, pady=12)
add_entry = ctk.CTkEntry(left, placeholder_text="Song number", width=110)
add_entry.pack(side="left", padx=3)
ctk.CTkButton(left, text="+ ADD", command=add,
    fg_color="#6555D9", width=100).pack(side="left", padx=3)

right = ctk.CTkFrame(content, fg_color="transparent")
right.grid(row=2, column=1, sticky="ew", padx=7, pady=12)
count = ctk.CTkLabel(right, text="0 TRACKS", text_color="#9294A8")
count.pack(side="left", padx=5)
remove_entry = ctk.CTkEntry(right, placeholder_text="Number", width=85)
remove_entry.pack(side="left", padx=3)
ctk.CTkButton(right, text="REMOVE", command=remove,
    fg_color="#963F52", width=85).pack(side="left", padx=3)

ctk.CTkButton(app, text="EXPORT PLAYLIST TO CSV",
    command=export, height=42, fg_color="#6555D9",
    hover_color="#5141B8").pack(fill="x", padx=37, pady=10)

status = ctk.CTkLabel(app, text="READY | iTunes Search API",
    text_color="#9294A8")
status.pack(pady=10)

app.mainloop()
