import tkinter as tk
import requests
from datetime import datetime

def trace_ip():
    ip = ip_entry.get().strip()
    result.delete("1.0", tk.END)

    if not ip:
        result.insert(tk.END, "[!] ERROR: Enter IP Address\n")
        return

    try:
        result.insert(tk.END, "[*] Initializing trace...\n")
        root.update()

        res = requests.get(
            f"http://ip-api.com/json/{ip}?fields=status,message,query,country,countryCode,region,regionName,city,zip,timezone,isp,org,as,lat,lon"
        )
        data = res.json()

        if data["status"] != "success":
            result.insert(tk.END, f"[!] ERROR: {data.get('message', 'Invalid IP')}\n")
            return

        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        result.insert(tk.END, f"[+] IP ADDRESS   : {data['query']}\n")
        result.insert(tk.END, f"[+] COUNTRY      : {data['country']} ({data['countryCode']})\n")
        result.insert(tk.END, f"[+] REGION       : {data['regionName']}\n")
        result.insert(tk.END, f"[+] CITY         : {data['city']}\n")
        result.insert(tk.END, f"[+] ZIP          : {data.get('zip','N/A')}\n")
        result.insert(tk.END, f"[+] TIMEZONE     : {data['timezone']}\n")
        result.insert(tk.END, f"[+] ISP          : {data['isp']}\n")
        result.insert(tk.END, f"[+] ORG          : {data.get('org','N/A')}\n")
        result.insert(tk.END, f"[+] ASN          : {data['as']}\n")
        result.insert(tk.END, f"[+] LATITUDE     : {data['lat']}\n")
        result.insert(tk.END, f"[+] LONGITUDE    : {data['lon']}\n")
        result.insert(tk.END, f"[+] TIMESTAMP    : {now}\n")

        result.insert(tk.END, "\n[*] TRACE COMPLETE\n")

    except Exception as e:
        result.insert(tk.END, f"[!] ERROR: {str(e)}\n")


# ===== GUI =====
root = tk.Tk()
root.title("IP TRACER")
root.geometry("600x460")
root.configure(bg="black")
root.resizable(False, False)

tk.Label(
    root,
    text=">> IP TRACER - DevRashmal <<",
    fg="#00ff00",
    bg="black",
    font=("Consolas", 20, "bold")
).pack(pady=10)

ip_entry = tk.Entry(
    root,
    bg="black",
    fg="#00ff00",
    insertbackground="#00ff00",
    font=("Consolas", 14),
    width=30,
    relief="solid",
    bd=1
)
ip_entry.pack(pady=5)

# 🔑 ENTER KEY FIX
ip_entry.bind("<Return>", lambda event: trace_ip())
ip_entry.focus_set()
root.bind("<Return>", lambda event: trace_ip())

tk.Button(
    root,
    text="TRACE",
    command=trace_ip,
    bg="black",
    fg="#00ff00",
    activebackground="black",
    activeforeground="#00ff00",
    font=("Consolas", 12, "bold"),
    bd=1,
    relief="solid"
).pack(pady=10)

result = tk.Text(
    root,
    bg="black",
    fg="#00ff00",
    insertbackground="#00ff00",
    font=("Consolas", 10),
    width=72,
    height=18,
    bd=1,
    relief="solid"
)
result.pack(padx=10, pady=5)

root.mainloop()
