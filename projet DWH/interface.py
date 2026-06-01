import tkinter as tk
from tkinter import messagebox
import subprocess
import sys
import os

# === Dossier du script (pour chemins absolus) ===
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ETL_SCRIPT = os.path.join(SCRIPT_DIR, "etl_pygrametl.py")
PBIX_FILE = os.path.join(SCRIPT_DIR, "DWH_Cardio.pbix")

# === Fonction : Lancer l'ETL ===
def run_etl():
    if not os.path.exists(ETL_SCRIPT):
        messagebox.showerror("Erreur", f"❌ Le fichier ETL est introuvable :\n{ETL_SCRIPT}")
        return

    try:
        result = subprocess.run(
            [sys.executable, ETL_SCRIPT],
            cwd=SCRIPT_DIR,
            capture_output=True,
            text=True,
            timeout=120  
        )
        if result.returncode == 0:
            messagebox.showinfo(
                "Succès", 
                "✅ ETL terminé avec succès !\nLes données sont prêtes dans Power BI."
            )
        else:
            error_msg = result.stderr if result.stderr else result.stdout
            messagebox.showerror("Erreur ETL", f"❌ Échec de l'ETL :\n{error_msg[:500]}...")
    except subprocess.TimeoutExpired:
        messagebox.showerror("Erreur", "❌ Le processus ETL a pris trop de temps (dépassement 2 min).")
    except Exception as e:
        messagebox.showerror("Exception", f"❌ Erreur inattendue :\n{str(e)}")

# === Fonction : Ouvrir Power BI ===
def open_powerbi():
    if not os.path.exists(PBIX_FILE):
        messagebox.showwarning("Fichier manquant", f"❌ Le fichier Power BI n'existe pas :\n{PBIX_FILE}")
        return

    try:
        os.startfile(PBIX_FILE)  # Windows only
    except Exception as e:
        messagebox.showinfo(
            "Info", 
            "💡 Power BI Desktop doit être installé.\n"
            "Ou ouvrez manuellement le fichier DWH_Cardio.pbix"
        )

# === Fonction : Lancer ETL puis ouvrir Power BI ===
def run_etl_and_open():
    if not os.path.exists(ETL_SCRIPT):
        messagebox.showerror("Erreur", f"❌ Fichier ETL manquant :\n{ETL_SCRIPT}")
        return
    run_etl()
    # Ouvrir Power BI seulement si le fichier existe après ETL
    if os.path.exists(PBIX_FILE):
        open_powerbi()

# === Interface graphique ===
root = tk.Tk()
root.title("🫀 Projet DWH - Contrôle")
root.geometry("450x250")
root.resizable(False, False)
root.configure(bg="#f5f7fa")

# Titre
tk.Label(
    root, 
    text="Projet Data Warehouse - Maladie Cardiaque", 
    font=("Arial", 12, "bold"),
    bg="#f5f7fa"
).pack(pady=15)

# Bouton 1 : Lancer ETL
btn_run = tk.Button(
    root, 
    text="🟢 Lancer le processus ETL", 
    command=run_etl, 
    height=2, 
    width=35, 
    bg="#4CAF50", 
    fg="white",
    font=("Arial", 10, "bold")
)
btn_run.pack(pady=8)

# Bouton 2 : Ouvrir Power BI
btn_pb = tk.Button(
    root, 
    text="📊 Ouvrir Power BI", 
    command=open_powerbi, 
    height=2, 
    width=35, 
    bg="#2196F3", 
    fg="white",
    font=("Arial", 10, "bold")
)
btn_pb.pack(pady=8)

# Bouton 3 : Lancer ETL + Ouvrir Power BI
btn_both = tk.Button(
    root, 
    text="🚀 Lancer ETL + Ouvrir Power BI", 
    command=run_etl_and_open, 
    height=2, 
    width=35, 
    bg="#9C27B0", 
    fg="white",
    font=("Arial", 10, "bold")
)
btn_both.pack(pady=8)

# Lancer l'interface
if __name__ == "__main__":
    root.mainloop()
