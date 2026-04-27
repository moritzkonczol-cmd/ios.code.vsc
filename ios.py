import subprocess
import time
import threading
import random

def hacker_cmd():
    """Das erste CMD-Fenster mit richtig hacker-mäßigem Scroll"""
    cmd = [
        "cmd.exe", "/c",
        "echo off && cls && color 0a && echo [SYSTEM BREACH INITIATED] && timeout /t 1 >nul && "
        "echo Accessing mainframe... && timeout /t 1 >nul && "
        ":loop && echo [DATA LEAK] User: %username% | IP: 192.168.%random:~-2%.%random:~-2% && "
        "echo Extracting passwords... && echo Credit cards found: 47 && echo Sending to darkweb... && "
        "timeout /t 0 >nul && goto loop"
    ]
    subprocess.Popen(cmd, creationflags=subprocess.CREATE_NEW_CONSOLE)

def spam_cmd():
    """Spammt 500 normale CMDs die schwer zu schließen sind"""
    for i in range(500):
        text = random.choice([
            "ERROR: System compromised",
            "WARNING: Credit card data leaking...",
            "You cannot close this window.",
            "HACK IN PROGRESS - DO NOT SHUT DOWN",
            "Sending files to server...",
            "Your IP has been logged"
        ])
        
        cmd = f"cmd.exe /c title HACKED_{i} && color 47 && echo {text} && echo. && echo You cannot close this. && pause >nul"
        subprocess.Popen(cmd, creationflags=subprocess.CREATE_NEW_CONSOLE)
        time.sleep(0.08)  # etwas Delay damit Windows nicht komplett abstürzt

# === START ===
if __name__ == "__main__":
    print("Starte Chaos in 2 Sekunden...")
    time.sleep(2)
    
    # 1. Das coole Hacker-CMD
    hacker_cmd()
    time.sleep(1.5)
    
    # 2. Die große Flut
    threading.Thread(target=spam_cmd, daemon=True).start()
    
    print("500 CMDs gestartet. Viel Spaß beim Schließen 😂")