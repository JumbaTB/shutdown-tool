import os
import tkinter as tk
N=0
time_hours=0
time_mins=0

def stop():
    if os.name=="nt":
        os.system("shutdown -a")
    else:
        os.system("sudo shutdown -c")



def sub():
    global N, time_hours, time_mins
    err=0
    try:
        time_hours=int(hours_entry.get())
        time_hours=abs(time_hours)
    except ValueError:
        err=1
    try:
        time_mins = int(mins_entry.get())
        time_mins=abs(time_mins)
    except ValueError:
        if err==1:
            err=3
        else:
            err=2
    if err==1:
        N+=1
        error_message.config(text=f"Invalid time (hours){'!'*N}")
    elif err==2:
        N+=1
        error_message.config(text=f"Invalid time (mins){'!'*N}")
    elif err==3:
        N+=1
        error_message.config(text=f"Invalid time (both){'!'*N}")
    else:
        N=0
        error_message.config(text="Valid time")
    hours_entry.delete(0, "end")
    mins_entry.delete(0, "end")



def init(time_hours, time_mins):
    try:
        time = time_hours * 60 + time_mins
    except TypeError:
        error_message.config(text="Input time")
        return
    if os.name=="nt":
        os.system(f"shutdown -s -t {time*60}")
    else:
        os.system(f"sudo shutdown -h +{time}")



root = tk.Tk()
root.geometry("225x80")
root.title("Shutdown")



frame = tk.Frame(root)
frame.grid(column=0, row=0)



hours_entry = tk.Entry(frame, width=22, background="dark gray")
hours_entry.grid(column=0, row=1)
hours_entry.insert(0, "Hours: ")

mins_entry = tk.Entry(frame, width=22, background="dark gray")
mins_entry.grid(column=0, row=2)
mins_entry.insert(0, "Minutes: ")



error_message=tk.Label(frame, text="")
error_message.grid(column=0, row=3)



submit=tk.Button(frame, text="Submit", command=sub)
submit.grid(column=1, row=1)

initialize = tk.Button(frame, text="init", command=lambda : init(time_hours, time_mins))
initialize.grid(column=2, row=3)

abort = tk.Button(frame, text="Stop", command=stop)
abort.grid(column=1, row=3)



root.mainloop()


