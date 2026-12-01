# PC Monitor

Készítette: Kimmel Márton  
Tantárgy: Szkript nyelvek Levelező 2026  
Dunaújvárosi Egyetem

## Leírás

A program a számítógép CPU, RAM és C: meghajtó
kihasználtságát mutatja százalékosan és grafikus sávokkal.
A frissítés gombbal újra lekérdezhetők az adatok.
Alul látható az utolsó frissítés időpontja.

## Használt modulok

- tkinter: grafikus felület
- tkinter.ttk: Progressbar
- datetime (tanult modul): now(), strftime()
- psutil (bemutatandó modul): cpu_percent(),
  virtual_memory(), disk_usage()
- km_monitor: saját modul

A tkinterben használt függvények és metódusok:
Tk(), Label(), Button(), pack(), config(), geometry(),
title(), resizable(), mainloop().

## Saját függvény és osztály

km_get_usage(): lekérdezi a CPU, RAM és lemez adatait.

KMMonitor: a program grafikus felületét kezelő osztály.
Az __init__() létrehozza a felületet, a km_refresh()
pedig frissíti az adatokat a gomb megnyomásakor.

## Futtatás

A program Windowsra készült.

A psutil telepítése:
pip install -r requirements.txt

Indítás:
python main.py
