import tkinter as tk
from tkinter import messagebox
import threading
import os
import yt_dlp
import pygame
import shutil
import random



if not os.path.exists("playlists"):
    os.makedirs("playlists", exist_ok=True)

loop = False
lpev = pygame.USEREVENT + 1
selectedsong = ""
selectedsong_name = ""
selectedfolderadsong = ""
selectedfolderremsong = ""
selectedtoplay = ""
playloop = False
pl = pygame.USEREVENT + 2
pygame.mixer.init()
pygame.display.init()

DOWNLOAD_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "downloads")
if not os.path.exists(DOWNLOAD_DIR):
    os.makedirs(DOWNLOAD_DIR)

def loop_check():
    global loop, lpev, playloop, pl
    if loop == True or playloop == True:
        for event in pygame.event.get():
            if event.type == lpev:
                play_selected_song()
                pygame.mixer.music.set_endevent(lpev)
            elif event.type == pl:
                print("event")
                selrnd_anplay()
                pygame.mixer.music.set_endevent(pl)
    root.after(5, loop_check)

                
def download_audio(url):
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': os.path.join(DOWNLOAD_DIR, '%(title)s.%(ext)s'),
        'ignoreerrors': True,
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

def run_download(url):
    try:
        status_label.config(text="Downloading...")
        download_audio(url)
        status_label.config(text="Download complete!")
        refresh_song_list()
    except Exception as e:
        status_label.config(text=f"Error: {str(e)}")

def on_download_click():
    url = entry.get().strip()
    if url:
        threading.Thread(target=run_download, args=(url,), daemon=True).start()
    else:
        status_label.config(text="Please enter a valid URL.")

def refresh_song_list():
    song_listbox.delete(0, tk.END)
    if os.path.exists(DOWNLOAD_DIR):
        files = [f for f in os.listdir(DOWNLOAD_DIR) if f.endswith('.mp3')]
        for file in files:
            song_listbox.insert(tk.END, file)
def refresh_song_list2():
    song_listbox2.delete(0, tk.END)
    if os.path.exists(DOWNLOAD_DIR):
        files = [f for f in os.listdir(DOWNLOAD_DIR) if f.endswith('.mp3')]
        for file in files:
            song_listbox2.insert(tk.END, file)
def lop():
    global loop, lpev
    if loop == False:
        loop = True
        pygame.mixer.music.set_endevent(lpev)
        loop_btn.config(fg="green")
    else:
        loop = False
        loop_btn.config(fg="black")

def play_selected_song():
    global selectedsong, selectedsong_name
    if selectedsong == "":
        now_playing_label.config(text=f"No song selected", fg="red")
        return
    pygame.mixer.music.load(selectedsong)
    pygame.mixer.music.play()
    now_playing_label.config(text=f"Now Playing: {selectedsong_name}", fg="gray")
    

def stop_song():
    global loop, playloop
    if loop == True:
        lop()
    playloop = False 
    pygame.mixer.music.stop()
    now_playing_label.config(text="Playback stopped")

def selectt():
    global selectedsong, selectedsong_name
    try:
        selected_index = song_listbox.curselection()
        if not selected_index:
            return
        
        song_name = song_listbox.get(selected_index)
        song_path = os.path.join(DOWNLOAD_DIR, song_name)
        selectedsong = song_path
        selectedsong_name = song_name
        selected_label.config(text=f"Selected: {song_name}")
    except Exception as e:
        messagebox.showerror("Playback Error", str(e))

def downloadtb():
    frame_del.pack_forget()
    frame_player.pack_forget()
    controls_frame.pack_forget()
    frame_texts.pack_forget()
    frame_down.pack(fill="x", padx=15, pady=10)
    frame_playing.pack_forget()
    frame_add.pack_forget()
    frame_play.pack_forget()
def hometb():
    frame_del.pack_forget()
    frame_playing.pack_forget()
    frame_add.pack_forget()
    frame_play.pack_forget()

    frame_player.pack(fill="both", expand=True, padx=15, pady=10)
    controls_frame.pack(pady=8)
    frame_texts.pack(fill="x", padx=15, pady=5)
    frame_down.pack_forget()
def playtb():
    frame_del.pack_forget()
    frame_down.pack_forget()
    frame_player.pack_forget()
    controls_frame.pack_forget()
    frame_texts.pack_forget()
    frame_playing.pack_forget()
    frame_add.pack_forget()

    frame_play.pack(fill="both", expand=True, padx=10, pady=8)
def cplay():
    name = plcreate.get().strip()
    pah = os.path.join("playlists", name)
    os.makedirs(pah, exist_ok=True)
    refresh_play_list()
def refresh_play_list():
    play_listbox.delete(0, tk.END)

    files = [f for f in os.listdir("playlists") if os.path.isdir(os.path.join("playlists", f))]
    for file in files:
        play_listbox.insert(tk.END, file)
def adsong():
    global selectedfolderadsong
    selected_index = play_listbox.curselection()
    if not selected_index:
        return
    song_name = play_listbox.get(selected_index)
    song_path = os.path.join("playlists", song_name)
    selectedfolderadsong = song_path
    print(selectedfolderadsong)
    frame_down.pack_forget()

    frame_playing.pack_forget()
    frame_add.pack_forget()
    frame_play.pack_forget()
    frame_add.pack(fill="both", expand=True, padx=10, pady=8)
    refresh_song_list2()
def addsong():
    global selectedfolderadsong
    selected_index = song_listbox2.curselection()
    if not selected_index:
        return
    song_name = song_listbox2.get(selected_index)
    song_path = os.path.join("downloads", song_name)
    print(song_path)
    shutil.copy(song_path, selectedfolderadsong)
def startplaylist():
    global selectedtoplay
    selected_index = play_listbox.curselection()
    if not selected_index:
        return
    song_name = play_listbox.get(selected_index)
    song_path = os.path.join("playlists", song_name)
    selectedtoplay = song_path
    frame_play.pack_forget()
    frame_playing.pack(fill="both", expand=True, padx=10, pady=8)
    print(selectedtoplay)
    startplay()
def startplay():
    global playloop, pl
    print("playloop started")
    playloop = True
    selrnd_anplay()
    pygame.mixer.music.set_endevent(pl)

def selrnd_anplay():
    global selectedtoplay, selectedsong, selectedsong_name
    print("selrnd started")
    if not os.path.exists(selectedtoplay):
        messagebox.showwarning("Error", "Path is invalid")
        return
    mp5_files = [f for f in os.listdir(selectedtoplay) if f.endswith('.mp3')]
    if not mp5_files:
        messagebox.showwarning("Warning", "The playlist is empty")
        hometb()
        return
    if len(mp5_files) < 2:
        messagebox.showwarning("Warning", "Not enough songs in the playlist!")
        hometb()
        return

    dasong = random.choice(mp5_files)
    selectedsong = os.path.join(selectedtoplay, dasong)
    selectedsong_name = dasong
    if os.path.isfile(selectedsong):
        play_selected_song()
    else:
        print("file does not exist")
def stopplay():
    global playloop, loop
    playloop = False
    loop = False 
    stop_song()
def smart_skip():
    global selectedtoplay, selectedsong, selectedsong_name
    songbefore = selectedsong
    if not songbefore:
        return
    if not os.path.exists(selectedtoplay):
        messagebox.showwarning("Error", "Path is invalid")
        return
    mp5_files = [f for f in os.listdir(selectedtoplay) if f.endswith('.mp3')]
    if not mp5_files:
        messagebox.showwarning("Warning", "The playlist is empty")
        return
    if len(mp5_files) < 2:
        messagebox.showwarning("Warning", "Not enough songs in the playlist!")
        hometb()
        return

    dasong = random.choice(mp5_files)
    selectedsong = os.path.join(selectedtoplay, dasong)
    selectedsong_name = dasong
    if os.path.isfile(selectedsong):
        if songbefore != selectedsong:
            play_selected_song()
        else:
            smart_skip()
    else:
        print("file does not exist") 
def resong():
    global selectedfolderremsong

    selected_index = play_listbox.curselection()
    if not selected_index:
        return
    song_name = play_listbox.get(selected_index)
    song_path = os.path.join("playlists", song_name)
    selectedfolderremsong = song_path
    song_listbox3.delete(0, tk.END)
    frame_play.pack_forget()
    frame_del.pack(fill="both", expand=True, padx=10, pady=8)
    print(selectedfolderremsong)
    song_listbox3.delete(0, tk.END)
    if os.path.exists(selectedfolderremsong):
        files = [f for f in os.listdir(selectedfolderremsong) if f.endswith('.mp3')]
        for file in files:
            song_listbox3.insert(tk.END, file)

def dels():
    global selectedfolderremsong
    selected_index = song_listbox3.curselection()
    if not selected_index:
        return
    song_name = song_listbox3.get(selected_index)
    song_path = os.path.join(selectedfolderremsong, song_name)
    print(song_path)
    os.remove(song_path)
    song_listbox3.delete(0, tk.END)
    if os.path.exists(selectedfolderremsong):
        files = [f for f in os.listdir(selectedfolderremsong) if f.endswith('.mp3')]
        for file in files:
            song_listbox3.insert(tk.END, file)

root = tk.Tk()
root.title("EZListen - Offline Music Player")
root.geometry("500x600")

frame_tabs = tk.Frame(root)
frame_tabs.pack(fill="x", padx=15, pady=10)

Home_tab = tk.Button(frame_tabs, text="Home", command=hometb, font=("Arial", 9))
Home_tab.grid(row=0, column=0, padx=5)

playlist_tab = tk.Button(frame_tabs, text="Playlists", command=playtb, font=("Arial", 9))
playlist_tab.grid(row=0, column=2, padx=5)

download_tab = tk.Button(frame_tabs, text="Download", command=downloadtb, font=("Arial", 9))
download_tab.grid(row=0, column=1, padx=5)

frame_down = tk.LabelFrame(root, text=" Download Song ", font=("Arial", 11, "bold"))
frame_down.pack(fill="x", padx=15, pady=10)

entry = tk.Entry(frame_down, width=45, font=("Arial", 11))
entry.pack(padx=10, pady=8)

download_btn = tk.Button(frame_down, text="Download MP3", command=on_download_click, font=("Arial", 10), bg="#4CAF50", fg="white")
download_btn.pack(pady=5)

status_label = tk.Label(frame_down, text="", font=("Arial", 9))
status_label.pack(pady=5)

frame_player = tk.LabelFrame(root, text=" Local Music Library ", font=("Arial", 11, "bold"))
frame_player.pack(fill="both", expand=True, padx=15, pady=10)

song_listbox = tk.Listbox(frame_player, font=("Arial", 10), selectbackground="#a6a6a6")
song_listbox.pack(fill="both", expand=True, padx=10, pady=8)

select_btn = tk.Button(frame_player, text="Select", command=selectt, font=("Arial", 9))
select_btn.pack(pady=5)

refresh_btn = tk.Button(frame_player, text="Refresh Library", command=refresh_song_list, font=("Arial", 9))
refresh_btn.pack(pady=5)

controls_frame = tk.Frame(frame_player)
controls_frame.pack(pady=8)

play_btn = tk.Button(controls_frame, text="Play Selected", command=play_selected_song, font=("Arial", 10), width=12)
play_btn.grid(row=0, column=0, padx=5)

stop_btn = tk.Button(controls_frame, text="Stop", command=stop_song, font=("Arial", 10), width=12)
stop_btn.grid(row=0, column=1, padx=5)

loop_btn = tk.Button(frame_player, text="Loop song", command=lop, font=("Arial", 9), fg="black")
loop_btn.pack(pady=5)

frame_texts = tk.Frame(root)
frame_texts.pack(fill="x", padx=15, pady=5)

now_playing_label = tk.Label(frame_texts, text="Now Playing: None", font=("Arial", 9, "italic"), fg="gray")
now_playing_label.pack(pady=5)

selected_label = tk.Label(frame_texts, text="Selected: None", font=("Arial", 9, "italic"), fg="gray")
selected_label.pack(pady=3)

frame_play = tk.LabelFrame(root, text=" Playlists ", font=("Arial", 11, "bold"))
frame_play.pack(fill="both", expand=True, padx=10, pady=8)

plcreate = tk.Entry(frame_play, width=45, font=("Arial", 11), background="blue", fg="white")
plcreate.pack(padx=10, pady=8)

crt = tk.Button(frame_play, text="Create Playlist", command=cplay, font=("Arial", 9), fg="black")
crt.pack(pady=5)

play_listbox = tk.Listbox(frame_play, font=("Arial", 10), selectbackground="#6c9fce")
play_listbox.pack(fill="both", expand=True, padx=10, pady=8)

refreshp_btn = tk.Button(frame_play, text="Refresh Playlists", command=refresh_play_list, font=("Arial", 9))
refreshp_btn.pack(pady=5)

adso_btn = tk.Button(frame_play, text="Add Songs", command=adsong, font=("Arial", 9))
adso_btn.pack(pady=5)

adso_btn = tk.Button(frame_play, text="Remove Songs", command=resong, font=("Arial", 9), background="red")
adso_btn.pack(pady=5)

start = tk.Button(frame_play, text="Start Playlist", command=startplaylist, font=("Arial", 9))
start.pack(pady=5)

frame_add = tk.LabelFrame(root, text=" Add Song ", font=("Arial", 11, "bold"))
frame_add.pack(fill="both", expand=True, padx=10, pady=8)

song_listbox2 = tk.Listbox(frame_add, font=("Arial", 10), selectbackground="#a6a6a6")
song_listbox2.pack(fill="both", expand=True, padx=10, pady=8)

addbt = tk.Button(frame_add, text="Add Song", command=addsong, font=("Arial", 9))
addbt.pack(pady=5)

frame_playing = tk.LabelFrame(root, text=" Playlist_Controls ", font=("Arial", 11, "bold"))
frame_playing.pack(fill="both", expand=True, padx=10, pady=8)

stopplaying = tk.Button(frame_playing, text="Stop playlist", command=stopplay, font=("Arial", 9))
stopplaying.grid(row=0, column=1, padx=10)

Restart = tk.Button(frame_playing, text="Restart Playlist", command=selrnd_anplay, font=("Arial", 9))
Restart.grid(row=0, column=2, padx=10)

skip = tk.Button(frame_playing, text="Skip Song", command=smart_skip, font=("Arial", 9))
skip.grid(row=0, column=3, padx=10)

frame_del = tk.LabelFrame(root, text=" Delete Songs ", font=("Arial", 11, "bold"), fg="red")
frame_del.pack(fill="both", expand=True, padx=10, pady=8)

song_listbox3 = tk.Listbox(frame_del, font=("Arial", 10), selectbackground="#ff0000")
song_listbox3.pack(fill="both", expand=True, padx=10, pady=8)

delete = tk.Button(frame_del, text="Delete Song", command=dels, font=("Arial", 9), background="red")
delete.pack(pady=5)

frame_del.pack_forget()
frame_down.pack_forget()
frame_play.pack_forget()
frame_playing.pack_forget()
frame_add.pack_forget()
refresh_play_list()
refresh_song_list()
root.after(5, loop_check)
root.mainloop()
