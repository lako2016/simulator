import time
import os

wysokosc = 0
predkosc = 0
paliwo = 100
silnik = False
spadochron = False
wystartowano = False

def ekran():
    os.system("cls" if os.name == "nt" else "clear")
    print("=" * 35)
    print("          ORBITAL 🚀")
    print("       SYMULATOR RAKIETY")
    print("=" * 35)
    print(f"Wysokosc:    {wysokosc} m")
    print(f"Predkosc:    {predkosc} m/s")
    print(f"Paliwo:      {paliwo}%")
    print(f"Silnik:      {'WLACZONY' if silnik else 'WYLACZONY'}")
    print(f"Spadochron:  {'OTWARTY' if spadochron else 'ZLOZONY'}")
    print("-" * 35)
    print("1. START RAKIETY")
    print("2. OTWORZ SPADOCHRON")
    print("3. TELEMETRIA")
    print("4. RESET")
    print("5. WYJSCIE")
    print("=" * 35)

while True:
    ekran()
    wybor = input("Wybierz opcje: ")

    if wybor == "1":
        if wystartowano:
            input("Rakieta juz wystartowala! ENTER...")
            continue

        if paliwo <= 0:
            input("Brak paliwa! ENTER...")
            continue

        wystartowano = True
        silnik = True

        print("\nSTART RAKIETY!")
        time.sleep(1)

        while paliwo > 0 and not spadochron:
            wysokosc += 10
            predkosc += 5
            paliwo -= 2

            ekran()
            print("RAKIETA W LOCIE!")
            time.sleep(0.3)

        silnik = False
        input("Silnik wylaczony. ENTER...")

    elif wybor == "2":
        if not wystartowano:
            input("Najpierw wystartuj! ENTER...")
        elif spadochron:
            input("Spadochron jest juz otwarty! ENTER...")
        elif wysokosc < 50:
            input("Za nisko! Minimalna wysokosc to 50 m. ENTER...")
        else:
            spadochron = True
            predkosc = max(2, predkosc // 3)
            input("SPADOCHRON OTWARTY! ENTER...")

    elif wybor == "3":
        ekran()
        print("\n--- TELEMETRIA ---")
        print("Status:", "W LOCIE" if wystartowano else "GOTOWY")
        print("Wysokosc:", wysokosc, "m")
        print("Predkosc:", predkosc, "m/s")
        print("Paliwo:", paliwo, "%")
        input("\nENTER, aby wrocic...")

    elif wybor == "4":
        wysokosc = 0
        predkosc = 0
        paliwo = 100
        silnik = False
        spadochron = False
        wystartowano = False
        input("Rakieta zresetowana! ENTER...")

    elif wybor == "5":
        print("Do zobaczenia w ORBITAL!")
        break

    else:
        input("Nieznana opcja! ENTER...")
