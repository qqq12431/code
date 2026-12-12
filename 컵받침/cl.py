import platform as a1
import subprocess as a2
import ctypes as a3

a4 = a1.system()

if a4 == "Windows":
    a5 = a3.windll.winmm
    a6 = "set cdaudio door closed"
    a5.mciSendStringW(a6, None, 0, None)
elif a4 == "Darwin":
    a2.run(["drutil", "tray", "close"], check=False)
elif a4 == "Linux":
    a2.run(["eject", "-t"], check=False)