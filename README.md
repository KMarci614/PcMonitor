# PC Monitor

**Készítette:** Kimmel Márton  
**Neptun Kód:** FXNH0V  
**Tantárgy:** Szkript nyelvek Levelező 2026  
**Intézmény:** Dunaújvárosi Egyetem

## A projekt leírása

Egyszerű, grafikus felülettel rendelkező Python alkalmazás, amely a számítógép erőforrásainak kihasználtságát jeleníti meg.

A program százalékos értékekkel és grafikus sávokkal mutatja a processzor, a memória és a C: meghajtó kihasználtságát.

## Funkciók

- Processzorkihasználtság megjelenítése
- Memóriahasználat megjelenítése
- Lemezhasználat megjelenítése
- Adatok frissítése gombnyomásra
- Utolsó frissítés időpontjának megjelenítése

## Modulok és használt függvények

### tkinter
A grafikus felület létrehozása és kezelése.

- Tk()
- Label()
- Button()
- pack()
- config()
- title()
- geometry()
- resizable()
- mainloop()

### tkinter.ttk
A grafikus sávok megjelenítése.

- Progressbar()

### datetime (tanult modul)
A frissítés időpontjának meghatározása.

- now()
- strftime()

### psutil (bemutatandó modul)
Rendszeradatok lekérdezése.

- cpu_percent()
- virtual_memory()
- disk_usage()

### km_monitor (saját modul)

- km_get_usage(): a processzor, a memória és a lemez kihasználtságának lekérdezése.

## Saját osztály

KMMonitor

- __init__(): a grafikus felület létrehozása.
- km_refresh(): az adatok lekérdezése és frissítése a grafikus felületen.

## Eseménykezelés

A Frissítés gomb megnyomásakor a km_refresh() metódus fut le.

## Telepítés és futtatás

A program Windows operációs rendszerhez készült.

A szükséges külső modul telepítése:

    python -m pip install -r requirements.txt

A program indítása:

    python main.py

## Jelenlegi állapot

A program elkészült és működőképes.
