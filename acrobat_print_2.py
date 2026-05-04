import os
import shutil
import subprocess
import time
from settings import (
    WIN_PRINTER_NAME,
    WIN_SOURCE_DIR
)

# Sökväg till Acrobat - dubbelkolla att denna stämmer på din dator
ACROBAT_EXE = r"C:\Program Files\Adobe\Acrobat DC\Acrobat\Acrobat.exe"

def get_target_dir():
    return os.path.join(WIN_SOURCE_DIR, "printed")

def print_with_acrobat(file_path):
    """
    Skriver ut via Adobe Acrobat CLI.
    Växeln /t betyder: Print to [file] [printer] [driver] [port]
    """
    args = [
        ACROBAT_EXE,
        "/t", 
        file_path, 
        WIN_PRINTER_NAME
    ]

    try:
        # Starta utskriften
        subprocess.Popen(args)
        
        # Ge Adobe lite tid att skicka filen till utskriftskön innan vi stänger det
        time.sleep(5) 
        
        # Stäng ner Acrobat så att det inte ligger kvar 100 processer i bakgrunden
        os.system("taskkill /f /im Acrobat.exe >nul 2>&1")
        
        return True
    except Exception as e:
        print(f"Fel vid utskrift med Adobe: {e}")
        return False



def main():
    target_dir = get_target_dir()
    os.makedirs(target_dir, exist_ok=True)

    while True:
        print("\n=== Adobe Acrobat Bib Printer ===")
        print("--- Skriv 'exit' för att avsluta ---")
        
        user_input = input("Startnummer: ").strip().lower()
        if user_input == 'exit':
            break
            
        try:
            start_nr = int(user_input)
            antal = int(input("Antal: "))
        except ValueError:
            print("❌ Felaktig inmatning. Ange siffror eller 'exit'.")
            continue

        print(f"\nSkriver ut {antal} filer till {WIN_PRINTER_NAME}...")

        for i in range(start_nr, start_nr + antal):
            filename = f"{i}.pdf"
            source_path = os.path.abspath(os.path.join(WIN_SOURCE_DIR, filename))

            if not os.path.exists(source_path):
                print(f"⚠️ Saknas: {filename}")
                continue

            if print_with_acrobat(source_path):
                target_path = os.path.join(target_dir, filename)
                try:
                    shutil.move(source_path, target_path)
                    print(f"✅ Skickat {filename}")
                except Exception as e:
                    print(f"⚠️ Filen utskriven men kunde inte flyttas: {e}")
            else:
                print(f"❌ Misslyckades med {filename}")

        print("\n--- Omgången klar! Återgår till start ---")

    print("Programmet avslutas.")

if __name__ == "__main__":
    main()
