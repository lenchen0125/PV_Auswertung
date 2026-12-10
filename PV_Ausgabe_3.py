# Importiert Tkinter für Fenster, Eingabefelder und Schaltflächen
import tkinter as tk

# Importiert Meldungsfenster für Fehlermeldungen
from tkinter import messagebox

# Importiert Matplotlib zur Erstellung von Diagrammen
import matplotlib

# Legt fest, dass Matplotlib mit Tkinter zusammenarbeitet
matplotlib.use("TkAgg")

# Importiert Figure, auf der die Diagramme gezeichnet werden
from matplotlib.figure import Figure

# Importiert die Funktionen, um Diagramme in Tkinter-Fenstern darzustellen
from matplotlib.backends.backend_tkagg import (
    FigureCanvasTkAgg,
    NavigationToolbar2Tk
)

# Importiert NumPy für mathematische Berechnungen und Zahlenfelder
import numpy as np


# =====================================================
# ALLGEMEINE DATEN
# =====================================================

# Speichert die zwölf Monatsnamen in einer Liste
MONATE = [
    "Januar", "Februar", "März", "April",
    "Mai", "Juni", "Juli", "August",
    "September", "Oktober", "November", "Dezember"
]

# Speichert die Namen der drei Eingabespalten
SPALTEN = [
    "Erzeugung (kWh)",
    "Eigenverbrauch (kWh)",
    "Netzbezug (kWh)"
]

# Erstellt eine Liste mit allen Stunden eines Tages von 00:00 bis 23:00 Uhr
STUNDEN = [f"{i:02d}:00" for i in range(24)]


# Speichert Beispieldaten für die monatliche Gesamtauswertung
BEISPIEL = [
    (829.75, 817.92, 118.77),
    (1143.70, 882.98, 40.83),
    (2561.27, 1089.76, 5.89),
    (3245, 854.09, 4.53),
    (4003.66, 1695.27, 4.34),
    (4106.94, 1742.10, 4.96),
    (3599.05, 1476.94, 4.16),
    (3561.07, 1724.50, 3.11),
    (2060.84, 831.39, 6.57),
    (1355.27, 837.19, 5.40),
    (845.68, 877.47, 140.78),
    (651.14, 933.93, 414),
]

# Übernimmt aus jeder Monatszeile nur den ersten Wert, also die Erzeugung
BEISPIEL_ERZEUGUNG = [werte[0] for werte in BEISPIEL]


# Speichert beispielhafte Erzeugungswerte für einen einzelnen Tag
# Jeder Wert beschreibt die Energie, die innerhalb einer Stunde erzeugt wurde
BEISPIEL_STUNDEN = [
    0, 0, 0, 0, 0, 0,
    0.1, 0.4, 0.9, 1.5, 2.0, 2.5,
    2.8, 2.6, 2.2, 1.7, 1.1, 0.6,
    0.2, 0.0, 0, 0, 0, 0
]


# =====================================================
# STARTFENSTER
# =====================================================

# Erstellt die Klasse für das Auswahlfenster und übernimmt die Funktionen von Tkinter
class Startfenster(tk.Tk):

    # Wird automatisch beim Erstellen des Fensters ausgeführt
    def __init__(self):

        # Initialisiert das eigentliche Tkinter-Fenster
        super().__init__()

        # Legt den Fenstertitel fest
        self.title("PV-Anlage: Auswertung")

        # Verhindert, dass die Fenstergröße verändert werden kann
        self.resizable(False, False)

        # Erstellt einen Rahmen für die Elemente im Fenster
        rahmen = tk.Frame(self, padx=30, pady=25)

        # Platziert den Rahmen im Fenster
        rahmen.pack()

        # Erstellt die Überschrift des Startfensters
        tk.Label(
            rahmen,
            text="PV-Anlage Auswertung",
            font=("Arial", 16, "bold")
        ).pack(pady=(0, 10))

        # Zeigt eine kurze Erklärung unter der Überschrift an
        tk.Label(
            rahmen,
            text="Welche Auswertung möchtest du durchführen?",
            font=("Arial", 11)
        ).pack(pady=(0, 20))

        # Erstellt die Schaltfläche für die gesamte monatliche PV-Auswertung
        tk.Button(
            rahmen,
            text="Gesamte PV-Anlage (monatlich)",
            width=35,
            height=2,
            bg="#FF6B6B",
            fg="black",
            command=self.gesamte_anlage
        ).pack(pady=5)

        # Erstellt die Schaltfläche für die reine monatliche Erzeugung
        tk.Button(
            rahmen,
            text="Nur PV-Erzeugung (monatlich)",
            width=35,
            height=2,
            bg="#4ECDC4",
            fg="black",
            command=self.nur_erzeugung
        ).pack(pady=5)

        # Erstellt die Schaltfläche für die stündliche Erzeugung eines Tages
        tk.Button(
            rahmen,
            text="PV-Erzeugung (stündlich)",
            width=35,
            height=2,
            bg="#FFE66D",
            fg="black",
            command=self.stuendliche_erzeugung
        ).pack(pady=5)

    # Wird ausgeführt, wenn die erste Schaltfläche angeklickt wird
    def gesamte_anlage(self):

        # Öffnet die Eingabemaske für die gesamte PV-Anlage
        AppGesamt()

        # Schließt das Startfenster
        self.destroy()

    # Wird ausgeführt, wenn die zweite Schaltfläche angeklickt wird
    def nur_erzeugung(self):

        # Öffnet die Eingabemaske für die monatliche Erzeugung
        AppErzeugung()

        # Schließt das Startfenster
        self.destroy()

    # Wird ausgeführt, wenn die dritte Schaltfläche angeklickt wird
    def stuendliche_erzeugung(self):

        # Öffnet die Eingabemaske für die stündliche Erzeugung
        AppStunden()

        # Schließt das Startfenster
        self.destroy()


# =====================================================
# 1. GESAMTE PV-ANLAGE
# =====================================================

# Erstellt die Klasse für die monatliche Gesamtauswertung
class AppGesamt(tk.Tk):

    # Wird beim Erstellen der Eingabemaske automatisch aufgerufen
    def __init__(self):

        # Initialisiert das Tkinter-Fenster
        super().__init__()

        # Legt den Fenstertitel fest
        self.title("PV-Anlage: Dateneingabe")

        # Verhindert eine Veränderung der Fenstergröße
        self.resizable(False, False)

        # Erstellt eine leere Liste für alle Eingabefelder
        self.eintraege = []

        # Ruft die Funktion zum Aufbau der Eingabemaske auf
        self._baue_formular()

    # Erstellt die Eingabemaske mit zwölf Monaten und drei Spalten
    def _baue_formular(self):

        # Erstellt einen Rahmen mit einem Abstand von 15 Pixeln
        rahmen = tk.Frame(self, padx=15, pady=15)

        # Zeigt den Rahmen im Fenster an
        rahmen.pack()

        # Erstellt die Überschrift für die Monatsspalte
        tk.Label(
            rahmen,
            text="Monat",
            font=("Arial", 10, "bold")
        ).grid(row=0, column=0, padx=5, pady=5)

        # Durchläuft die drei Namen der Eingabespalten
        for j, name in enumerate(SPALTEN, start=1):

            # Erstellt die jeweilige Spaltenüberschrift
            tk.Label(
                rahmen,
                text=name,
                font=("Arial", 10, "bold")
            ).grid(row=0, column=j, padx=5, pady=5)

        # Durchläuft alle zwölf Monate und nummeriert die Tabellenzeilen
        for i, monat in enumerate(MONATE, start=1):

            # Erstellt die Beschriftung für den jeweiligen Monat
            tk.Label(
                rahmen,
                text=monat,
                anchor="w",
                width=12
            ).grid(row=i, column=0, sticky="w")

            # Erstellt eine leere Liste für die drei Eingabefelder des Monats
            zeile = []

            # Wiederholt die Erstellung der Eingabefelder dreimal
            for j in range(3):

                # Erstellt ein Eingabefeld für einen Zahlenwert
                e = tk.Entry(
                    rahmen,
                    width=18,
                    justify="right"
                )

                # Positioniert das Eingabefeld in der passenden Tabellenzelle
                e.grid(
                    row=i,
                    column=j + 1,
                    padx=5,
                    pady=2
                )

                # Speichert das Eingabefeld in der Monatsliste
                zeile.append(e)

            # Speichert alle drei Eingabefelder in der Hauptliste
            self.eintraege.append(zeile)

        # Erstellt einen zusätzlichen Rahmen für die Schaltflächen
        knoepfe = tk.Frame(rahmen)

        # Positioniert den Rahmen unterhalb der Eingabetabelle
        knoepfe.grid(
            row=14,
            column=0,
            columnspan=4,
            pady=(15, 0)
        )

        # Erstellt die Schaltfläche zum Laden der Beispieldaten
        tk.Button(
            knoepfe,
            text="Beispieldaten laden",
            command=self.lade_beispiel
        ).pack(side="left", padx=5)

        # Erstellt die Schaltfläche zum Leeren aller Eingabefelder
        tk.Button(
            knoepfe,
            text="Felder leeren",
            command=self.leeren
        ).pack(side="left", padx=5)

        # Erstellt die Schaltfläche zum Erstellen der Diagramme
        tk.Button(
            knoepfe,
            text="Diagramm erstellen",
            command=self.diagramm,
            bg="#4CAF50",
            fg="white"
        ).pack(side="left", padx=5)

    # Lädt die festgelegten Beispieldaten in die Eingabefelder
    def lade_beispiel(self):

        # Geht gleichzeitig durch die Eingabefelder und die Beispieldaten
        for zeile, werte in zip(self.eintraege, BEISPIEL):

            # Geht durch jedes Eingabefeld und den dazugehörigen Beispielwert
            for e, w in zip(zeile, werte):

                # Entfernt den bisherigen Inhalt des Eingabefeldes
                e.delete(0, tk.END)

                # Schreibt den neuen Beispielwert in das Eingabefeld
                e.insert(0, str(w))

    # Leert sämtliche Eingabefelder der Tabelle
    def leeren(self):

        # Durchläuft alle Monatszeilen
        for zeile in self.eintraege:

            # Durchläuft die drei Eingabefelder jeder Monatszeile
            for e in zeile:

                # Löscht den gesamten Inhalt des jeweiligen Feldes
                e.delete(0, tk.END)

    # Liest die Eingaben aus und überprüft sie auf Fehler
    def lese_daten(self):

        # Erstellt ein Zahlenfeld mit zwölf Zeilen und drei Spalten
        daten = np.zeros((12, 3))

        # Durchläuft alle Monatszeilen
        for i, zeile in enumerate(self.eintraege):

            # Durchläuft die drei Eingabefelder eines Monats
            for j, e in enumerate(zeile):

                # Liest den Inhalt aus und ersetzt Kommas durch Punkte
                text = e.get().strip().replace(",", ".")

                # Prüft, ob das Eingabefeld leer ist
                if text == "":
                    raise ValueError(
                        f"{MONATE[i]}: '{SPALTEN[j]}' ist leer."
                    )

                # Versucht, den eingegebenen Text in eine Zahl umzuwandeln
                try:
                    wert = float(text)

                # Wird ausgeführt, wenn keine gültige Zahl eingegeben wurde
                except ValueError:
                    raise ValueError(
                        f"{MONATE[i]}: '{SPALTEN[j]}' ist keine Zahl."
                    )

                # Prüft, ob der eingegebene Wert negativ ist
                if wert < 0:
                    raise ValueError(
                        f"{MONATE[i]}: '{SPALTEN[j]}' darf nicht negativ sein."
                    )

                # Speichert den geprüften Wert an der passenden Tabellenposition
                daten[i, j] = wert

            # Prüft, ob der Eigenverbrauch größer als die Erzeugung ist
            #if daten[i, 1] > daten[i, 0]:
                #raise ValueError(
                    #f"{MONATE[i]}: Der Eigenverbrauch kann nicht "
                    #f"größer als die Erzeugung sein."
                #)

        # Gibt die vollständig eingelesenen Daten zurück
        return daten

    # Erstellt die beiden monatlichen Diagramme
    def diagramm(self):

        # Versucht, alle Eingabedaten einzulesen und zu überprüfen
        try:
            d = self.lese_daten()

        # Fängt mögliche Eingabefehler ab
        except ValueError as fehler:

            # Zeigt eine Fehlermeldung im Fenster an
            messagebox.showerror("Eingabefehler", str(fehler))

            # Beendet die Funktion, wenn ein Fehler aufgetreten ist
            return

        # Holt die Erzeugungswerte aus der ersten Spalte
        erzeugung = d[:, 0]

        # Holt die Eigenverbrauchswerte aus der zweiten Spalte
        eigen = d[:, 1]

        # Holt die Netzbezugswerte aus der dritten Spalte
        netz = d[:, 2]

        # Berechnet die Einspeisung durch Abzug des Eigenverbrauchs von der Erzeugung, kann nicht negtiv werden
        einspeisung = np.maximum(erzeugung-eigen,0)

        # Berechnet die Eigenverbrauchsquote in Prozent
        eigenquote = (
            eigen.sum() / erzeugung.sum() * 100
            if erzeugung.sum() else 0
        )

        # Berechnet den gesamten Stromverbrauch aus Eigenverbrauch und Netzbezug
        gesamtverbrauch = eigen.sum() + netz.sum()

        # Berechnet den Autarkiegrad in Prozent
        autarkie = (
            eigen.sum() / gesamtverbrauch * 100
            if gesamtverbrauch else 0
        )

        # Öffnet ein neues Fenster für die Diagramme
        fenster = tk.Toplevel(self)

        # Legt den Titel des Auswertungsfensters fest
        fenster.title("PV-Anlage: Auswertung")

        # Erstellt die Zeichenfläche für zwei Diagramme untereinander
        fig = Figure(figsize=(12, 7))

        # Erstellt das erste Diagramm im oberen Bereich
        ax1 = fig.add_subplot(2, 1, 1)

        # Erstellt das zweite Diagramm im unteren Bereich
        ax2 = fig.add_subplot(2, 1, 2)

        # Erstellt die Positionen der zwölf Monate auf der X-Achse
        x = np.arange(12)

        # Legt die Breite der Säulen fest
        b = 0.27

        # Zeichnet die monatliche Erzeugung als Säulen links von der Monatsmitte
        ax1.bar(
            x - b, erzeugung, b,
            label="Erzeugung",
            color="#D55448"
        )

        # Zeichnet den monatlichen Eigenverbrauch als Säulen in der Mitte
        ax1.bar(
            x, eigen, b,
            label="Eigenverbrauch",
            color="#FFA557"
        )

        # Zeichnet den monatlichen Netzbezug als Säulen rechts von der Monatsmitte
        ax1.bar(
            x + b, netz, b,
            label="Netzbezug",
            color="#896E69"
        )

        # Legt die zwölf Monatspositionen auf der X-Achse fest
        ax1.set_xticks(x)

        # Zeigt die Monatsnamen in abgekürzter Form an
        ax1.set_xticklabels([m[:3] for m in MONATE])

        # Beschriftet die Y-Achse mit der Energieeinheit
        ax1.set_ylabel("Energie (kWh)")

        # Legt den Titel des ersten Diagramms fest
        ax1.set_title(
            "Erzeugung, Eigenverbrauch und Netzbezug pro Monat"
        )

        # Zeigt die Legende mit den drei Datenreihen an
        ax1.legend()

        # Zeichnet ein dezentes Gitternetz auf der Y-Achse
        ax1.grid(axis="y", alpha=0.3)

        # Zeichnet den Eigenverbrauch als blaue Säulen
        ax2.bar(
            x, eigen,
            label="Eigenverbrauch",
            color="#5F968E"
        )

        # Zeichnet die Einspeisung oberhalb der Eigenverbrauchssäulen
        ax2.bar(
            x, einspeisung,
            bottom=eigen,
            label="Einspeisung (Erzeugung − Eigenverbrauch)",
            color="#E05858"
        )

        # Zeichnet den Netzbezug zusätzlich als graue Linie
        ax2.plot(
            x, netz,
            "o-",
            color="#615049",
            label="Netzbezug"
        )

        # Legt die Monatspositionen auf der X-Achse fest
        ax2.set_xticks(x)

        # Zeigt die abgekürzten Monatsnamen auf der X-Achse an
        ax2.set_xticklabels([m[:3] for m in MONATE])

        # Beschriftet die Y-Achse mit der Energieeinheit
        ax2.set_ylabel("Energie (kWh)")

        # Zeigt Eigenverbrauchsquote und Autarkiegrad im Diagrammtitel an
        ax2.set_title(
            f"Verwendung der Erzeugung | "
            f"Eigenverbrauchsquote: {eigenquote:.1f} % | "
            f"Autarkiegrad: {autarkie:.1f} %"
        )

        # Zeigt die Legende des zweiten Diagramms an
        ax2.legend()

        # Zeichnet das Gitternetz für eine bessere Ablesbarkeit
        ax2.grid(axis="y", alpha=0.3)

        # Passt die Abstände der Diagramme automatisch an
        fig.tight_layout()

        # Verbindet die Matplotlib-Zeichenfläche mit dem Tkinter-Fenster
        canvas = FigureCanvasTkAgg(fig, master=fenster)

        # Zeichnet das Diagramm
        canvas.draw()

        # Erstellt die Werkzeugleiste mit Zoom- und Speicherfunktionen
        NavigationToolbar2Tk(canvas, fenster)

        # Zeigt das Diagramm im Fenster an
        canvas.get_tk_widget().pack(
            fill="both",
            expand=True
        )


# =====================================================
# 2. NUR PV-ERZEUGUNG (MONATLICH)
# =====================================================

# Erstellt die Klasse für die reine monatliche Erzeugung
class AppErzeugung(tk.Tk):

    # Wird beim Erstellen der Eingabemaske automatisch aufgerufen
    def __init__(self):

        # Initialisiert das Tkinter-Fenster
        super().__init__()

        # Legt den Fenstertitel fest
        self.title("PV-Anlage: Nur Erzeugung")

        # Verhindert eine Veränderung der Fenstergröße
        self.resizable(False, False)

        # Erstellt eine leere Liste für die zwölf Eingabefelder
        self.eintraege = []

        # Baut die Eingabemaske auf
        self._baue_formular()

    # Erstellt die Tabelle für die monatliche Erzeugung
    def _baue_formular(self):

        # Erstellt einen Rahmen mit Innenabstand
        rahmen = tk.Frame(self, padx=20, pady=15)

        # Platziert den Rahmen im Fenster
        rahmen.pack()

        # Erstellt die Überschrift für die Monatsspalte
        tk.Label(
            rahmen,
            text="Monat",
            font=("Arial", 10, "bold")
        ).grid(row=0, column=0, padx=10, pady=5)

        # Erstellt die Überschrift für die Erzeugungsspalte
        tk.Label(
            rahmen,
            text="Erzeugung (kWh)",
            font=("Arial", 10, "bold")
        ).grid(row=0, column=1, padx=10, pady=5)

        # Durchläuft die zwölf Monate
        for i, monat in enumerate(MONATE, start=1):

            # Zeigt den Monatsnamen links neben dem Eingabefeld an
            tk.Label(
                rahmen,
                text=monat,
                anchor="w",
                width=12
            ).grid(row=i, column=0, sticky="w")

            # Erstellt ein Eingabefeld für die monatliche Erzeugung
            e = tk.Entry(
                rahmen,
                width=20,
                justify="right"
            )

            # Positioniert das Eingabefeld in der Tabelle
            e.grid(
                row=i,
                column=1,
                padx=10,
                pady=2
            )

            # Speichert das Eingabefeld in der Liste
            self.eintraege.append(e)

        # Erstellt einen Rahmen für die drei Schaltflächen
        knoepfe = tk.Frame(rahmen)

        # Positioniert den Rahmen unterhalb der Tabelle
        knoepfe.grid(
            row=14,
            column=0,
            columnspan=2,
            pady=(15, 0)
        )

        # Erstellt die Schaltfläche zum Laden der Beispieldaten
        tk.Button(
            knoepfe,
            text="Beispieldaten laden",
            command=self.lade_beispiel
        ).pack(side="left", padx=5)

        # Erstellt die Schaltfläche zum Leeren der Eingabefelder
        tk.Button(
            knoepfe,
            text="Felder leeren",
            command=self.leeren
        ).pack(side="left", padx=5)

        # Erstellt die Schaltfläche zum Erstellen des Diagramms
        tk.Button(
            knoepfe,
            text="Diagramm erstellen",
            command=self.diagramm,
            bg="#4CAF50",
            fg="white"
        ).pack(side="left", padx=5)

    # Lädt die monatlichen Beispieldaten in die Eingabefelder
    def lade_beispiel(self):

        # Geht alle Eingabefelder und die zwölf Beispielwerte durch
        for e, wert in zip(self.eintraege, BEISPIEL_ERZEUGUNG):

            # Entfernt den bisherigen Inhalt des Feldes
            e.delete(0, tk.END)

            # Trägt den jeweiligen Beispielwert ein
            e.insert(0, str(wert))

    # Leert alle zwölf Eingabefelder
    def leeren(self):

        # Durchläuft jedes Eingabefeld
        for e in self.eintraege:

            # Entfernt den gesamten Inhalt des Feldes
            e.delete(0, tk.END)

    # Liest die monatlichen Erzeugungswerte ein und kontrolliert sie
    def lese_daten(self):

        # Erstellt ein Zahlenfeld mit zwölf Elementen
        daten = np.zeros(12)

        # Durchläuft alle Monate und ihre Eingabefelder
        for i, e in enumerate(self.eintraege):

            # Liest den Text und ersetzt ein Dezimalkomma durch einen Punkt
            text = e.get().strip().replace(",", ".")

            # Prüft, ob der Monat keinen eingetragenen Wert besitzt
            if text == "":
                raise ValueError(
                    f"{MONATE[i]}: Die Erzeugung ist leer."
                )

            # Versucht, den Text in eine Zahl umzuwandeln
            try:
                wert = float(text)

            # Meldet einen Fehler, wenn keine Zahl eingegeben wurde
            except ValueError:
                raise ValueError(
                    f"{MONATE[i]}: Die Erzeugung ist keine Zahl."
                )

            # Prüft, ob der Erzeugungswert negativ ist
            if wert < 0:
                raise ValueError(
                    f"{MONATE[i]}: Die Erzeugung darf nicht negativ sein."
                )

            # Speichert den geprüften Wert an der richtigen Monatsposition
            daten[i] = wert

        # Gibt die zwölf Erzeugungswerte zurück
        return daten

    # Erstellt das Säulendiagramm für die monatliche Erzeugung
    def diagramm(self):

        # Versucht, die Eingabedaten einzulesen
        try:
            erzeugung = self.lese_daten()

        # Fängt Fehler bei den Eingaben ab
        except ValueError as fehler:

            # Zeigt die genaue Fehlermeldung an
            messagebox.showerror("Eingabefehler", str(fehler))

            # Beendet die Diagrammerstellung
            return

        # Öffnet ein neues Fenster für das Diagramm
        fenster = tk.Toplevel(self)

        # Legt den Fenstertitel fest
        fenster.title("PV-Anlage: Monatliche Erzeugung")

        # Erstellt die Zeichenfläche mit einer Breite von elf und Höhe von sechs Zoll
        fig = Figure(figsize=(11, 6))

        # Erstellt einen Diagrammbereich auf der Zeichenfläche
        ax = fig.add_subplot(1, 1, 1)

        # Erstellt zwölf Positionen für die Monatsbalken
        x = np.arange(12)

        # Zeichnet die monatlichen Erzeugungswerte als Säulendiagramm
        ax.bar(
            x,
            erzeugung,
            width=0.6,
            color="#EC96A4",
            label="PV-Erzeugung"
        )

        # Legt die Positionen der Monatsbeschriftungen fest
        ax.set_xticks(x)

        # Zeigt die vollständigen Monatsnamen leicht schräg an
        ax.set_xticklabels(MONATE, rotation=30, ha="right")

        # Beschriftet die Y-Achse mit der Einheit kWh
        ax.set_ylabel("Erzeugung (kWh)")

        # Beschriftet die X-Achse mit Monat
        ax.set_xlabel("Monat")

        # Zeigt die gesamte Jahreserzeugung automatisch im Titel an
        ax.set_title(
            f"Monatliche PV-Erzeugung | "
            f"Jahreserzeugung: {erzeugung.sum():.1f} kWh"
        )

        # Zeigt die Legende des Diagramms an
        ax.legend()

        # Zeichnet ein Gitternetz auf der Y-Achse
        ax.grid(axis="y", alpha=0.3)

        # Passt die Abstände automatisch an
        fig.tight_layout()

        # Verbindet die Zeichenfläche mit dem Tkinter-Fenster
        canvas = FigureCanvasTkAgg(fig, master=fenster)

        # Zeichnet das Diagramm
        canvas.draw()

        # Erstellt die Werkzeugleiste mit Zoom- und Speicherfunktionen
        NavigationToolbar2Tk(canvas, fenster)

        # Zeigt das Diagramm im Fenster an
        canvas.get_tk_widget().pack(
            fill="both",
            expand=True
        )


# =====================================================
# 3. PV-ERZEUGUNG (STÜNDLICH)
# =====================================================

# Erstellt die Klasse für die stündliche Erzeugung eines einzelnen Tages
class AppStunden(tk.Tk):

    # Wird beim Erstellen der stündlichen Eingabemaske automatisch aufgerufen
    def __init__(self):

        # Initialisiert das Tkinter-Fenster
        super().__init__()

        # Legt den Fenstertitel fest
        self.title("PV-Anlage: Stündliche Erzeugung")

        # Verhindert eine Veränderung der Fenstergröße
        self.resizable(False, False)

        # Erstellt eine leere Liste für die 24 Eingabefelder
        self.eintraege = []

        # Erstellt die stündliche Eingabetabelle
        self._baue_formular()

    # Erstellt die Tabelle mit 24 Stunden und 24 Eingabefeldern
    def _baue_formular(self):

        # Erstellt einen Rahmen mit Innenabstand
        rahmen = tk.Frame(self, padx=25, pady=15)

        # Platziert den Rahmen im Fenster
        rahmen.pack()

        # Erstellt die Überschrift für die Stunden
        tk.Label(
            rahmen,
            text="Stunde",
            font=("Arial", 10, "bold")
        ).grid(row=0, column=0, padx=15, pady=5)

        # Erstellt die Überschrift für die Erzeugungswerte
        tk.Label(
            rahmen,
            text="Erzeugung (kW)",
            font=("Arial", 10, "bold")
        ).grid(row=0, column=1, padx=15, pady=5)

        # Durchläuft alle 24 Stunden des Tages
        for i, stunde in enumerate(STUNDEN, start=1):

            # Zeigt die jeweilige Stunde links in der Tabelle an
            tk.Label(
                rahmen,
                text=stunde,
                width=12,
                anchor="w"
            ).grid(
                row=i,
                column=0,
                sticky="w"
            )

            # Erstellt ein Eingabefeld für die Erzeugung dieser Stunde
            e = tk.Entry(
                rahmen,
                width=20,
                justify="right"
            )

            # Positioniert das Eingabefeld rechts neben der Stunde
            e.grid(
                row=i,
                column=1,
                padx=15,
                pady=2
            )

            # Speichert das Eingabefeld in der Liste
            self.eintraege.append(e)

        # Erstellt einen eigenen Rahmen für die Schaltflächen
        knoepfe = tk.Frame(rahmen)

        # Positioniert die Schaltflächen unterhalb der 24 Eingabefelder
        knoepfe.grid(
            row=25,
            column=0,
            columnspan=2,
            pady=(15, 0)
        )

        # Erstellt die Schaltfläche zum Laden der stündlichen Beispieldaten
        tk.Button(
            knoepfe,
            text="Beispieldaten laden",
            command=self.lade_beispiel
        ).pack(side="left", padx=5)

        # Erstellt die Schaltfläche zum Leeren aller Stundenfelder
        tk.Button(
            knoepfe,
            text="Felder leeren",
            command=self.leeren
        ).pack(side="left", padx=5)

        # Erstellt die Schaltfläche zum Erstellen des stündlichen Diagramms
        tk.Button(
            knoepfe,
            text="Diagramm erstellen",
            command=self.diagramm,
            bg="#4CAF50",
            fg="white"
        ).pack(side="left", padx=5)

    # Lädt die 24 beispielhaften Stundenwerte in die Tabelle
    def lade_beispiel(self):

        # Geht gleichzeitig alle Eingabefelder und Beispielwerte durch
        for e, wert in zip(
            self.eintraege,
            BEISPIEL_STUNDEN
        ):

            # Löscht den bisherigen Inhalt des Eingabefeldes
            e.delete(0, tk.END)

            # Trägt den jeweiligen stündlichen Beispielwert ein
            e.insert(0, str(wert))

    # Leert sämtliche 24 Eingabefelder
    def leeren(self):

        # Durchläuft alle stündlichen Eingabefelder
        for e in self.eintraege:

            # Entfernt den gesamten Inhalt des jeweiligen Feldes
            e.delete(0, tk.END)

    # Liest die stündlichen Erzeugungswerte ein und kontrolliert sie
    def lese_daten(self):

        # Erstellt ein Zahlenfeld mit 24 Elementen für die Stundenwerte
        daten = np.zeros(24)

        # Durchläuft alle 24 Eingabefelder und nummeriert sie von null bis 23
        for i, e in enumerate(self.eintraege):

            # Liest den eingegebenen Text und ersetzt Kommas durch Punkte
            text = e.get().strip().replace(",", ".")

            # Prüft, ob das Eingabefeld leer ist
            if text == "":
                raise ValueError(
                    f"{STUNDEN[i]} Uhr: Die Erzeugung ist leer."
                )

            # Versucht, den eingegebenen Text in eine Zahl umzuwandeln
            try:
                wert = float(text)

            # Wird ausgeführt, wenn keine gültige Zahl eingegeben wurde
            except ValueError:
                raise ValueError(
                    f"{STUNDEN[i]} Uhr: Die Erzeugung ist keine Zahl."
                )

            # Prüft, ob der Erzeugungswert negativ ist
            if wert < 0:
                raise ValueError(
                    f"{STUNDEN[i]} Uhr: Die Erzeugung darf "
                    f"nicht negativ sein."
                )

            # Speichert den geprüften Wert an der passenden Stundenposition
            daten[i] = wert

        # Gibt alle 24 geprüften Stundenwerte zurück
        return daten

    # Erstellt das Liniendiagramm für die stündliche PV-Erzeugung
    def diagramm(self):

        # Versucht, alle Stundenwerte einzulesen und zu überprüfen
        try:
            erzeugung = self.lese_daten()

        # Fängt mögliche Eingabefehler ab
        except ValueError as fehler:

            # Zeigt die genaue Fehlermeldung in einem Fenster an
            messagebox.showerror(
                "Eingabefehler",
                str(fehler)
            )

            # Beendet die Diagrammerstellung bei einem Eingabefehler
            return

        # Addiert alle 24 Stundenwerte zur gesamten Tageserzeugung
        tageserzeugung = erzeugung.sum()

        # Öffnet ein neues Fenster für das stündliche Diagramm
        fenster = tk.Toplevel(self)

        # Legt den Titel des Auswertungsfensters fest
        fenster.title("PV-Anlage: Stündliche Erzeugung")

        # Erstellt die Zeichenfläche mit einer Breite von elf und Höhe von sechs Zoll
        fig = Figure(figsize=(11, 6))

        # Erstellt einen Diagrammbereich auf der Zeichenfläche
        ax = fig.add_subplot(1, 1, 1)

        # Erstellt 24 Positionen für die Stunden auf der X-Achse
        x = np.arange(24)

        # Zeichnet die stündliche Erzeugung als rosa Linie mit Markierungspunkten
        ax.plot(
            x,
            erzeugung,
            marker="o",
            markersize=5,
            linewidth=2,
            color="#1995AD",
            label="PV-Erzeugung"
        )

        # Legt die 24 Stundenpositionen auf der X-Achse fest
        ax.set_xticks(x)

        # Zeigt die Stundenbeschriftungen schräg an, damit sie lesbar bleiben
        ax.set_xticklabels(STUNDEN, rotation=45, ha="right")

        # Beschriftet die X-Achse mit Uhrzeit
        ax.set_xlabel("Uhrzeit")

        # Beschriftet die Y-Achse mit der erzeugten Energie pro Stunde
        ax.set_ylabel("Erzeugung (kWh pro Stunde)")

        # Zeigt den Verlauf und die gesamte Tageserzeugung im Diagrammtitel an
        ax.set_title(
            f"Stündliche PV-Erzeugung | "
            f"Tageserzeugung: {tageserzeugung:.2f} kW"
        )

        # Zeigt die Legende mit der Bezeichnung der Datenlinie an
        ax.legend()

        # Zeichnet ein Gitternetz für eine bessere Ablesbarkeit
        ax.grid(True, alpha=0.3)

        # Passt die Abstände im Diagramm automatisch an
        fig.tight_layout()

        # Verbindet die Matplotlib-Zeichenfläche mit dem Tkinter-Fenster
        canvas = FigureCanvasTkAgg(
            fig,
            master=fenster
        )

        # Zeichnet das fertige Diagramm
        canvas.draw()

        # Erstellt die Werkzeugleiste mit Zoom- und Speicherfunktionen
        NavigationToolbar2Tk(
            canvas,
            fenster
        )

        # Zeigt das Diagramm im Auswertungsfenster an
        canvas.get_tk_widget().pack(
            fill="both",
            expand=True
        )


# =====================================================
# PROGRAMMSTART
# =====================================================

# Prüft, ob diese Python-Datei direkt gestartet wurde
if __name__ == "__main__":

    # Erstellt das Startfenster und startet die Tkinter-Ereignisschleife
    Startfenster().mainloop()
