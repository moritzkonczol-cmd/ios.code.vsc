import tkinter as tk
from tkinter import messagebox
import threading
import time

def fake_extraction():
    for i in range(35):
        time.sleep(0.35)
        def popup():
            root = tk.Tk()
            root.withdraw()
            messagebox.showerror(
                title="🔴 CRITICAL SECURITY ALERT 🔴",
                message=f"EXTRACTING CREDIT CARD INFORMATION...\n\n"
                        f"Card: XXXX XXXX XXXX {str(1000 + i*7)[-4:]}\n"
                        f"Expiry: 0{i%12+1}/{(2025 + i%4)}\n"
                        f"CVV: {str(100 + i)[-3:]}\n\n"
                        "Do NOT close this window."
            )
            root.destroy()
        threading.Thread(target=popup, daemon=True).start()

if __name__ == "__main__":
    print("Launcher v1.2.3 starting...")
    time.sleep(1.8)
    fake_extraction()