
aanmeldingen = set()   # set met de namen van alle aangemelde personen
playlist = []          # list met tuples: (artiest, titel)
status = {}            # dict: naam -> (betaald, aanwezig)


# --- Functie voor het menu ---
def toon_menu():
    """Laat het hoofdmenu zien en geef de gekozen optie terug."""
    print("\n===== Schoolfeest Beheer =====")
    print("1. Registreer aanmeldingen")
    print("2. Bekijk aanmeldingen")
    print("3. Voeg je favoriete nummer toe aan de playlist")
    print("4. Bekijk playlist")
    print("5. Verwerk betaling")
    print("6. Verwerk aanwezigheid")
    print("7. Bekijk status")
    print("8. Einde programma")
    print("=============================")
    return input("Kies je optie (1-8): ").strip()


# --- Optie 1 ---
def registreer_aanmeldingen():
    """Lees komma-gescheiden namen en zet ze in de set."""
    invoer = input("Geef de namen op, gescheiden door komma's: ")
    namen = invoer.split(",")

    for naam in namen:
        naam = naam.strip()          # verwijder spaties voor en achter de naam
        if naam == "":               # sla lege stukken over
            continue

        if naam in aanmeldingen:
            print(f"{naam} is al aangemeld.")
        else:
            aanmeldingen.add(naam)   # een set zorgt dat een naam niet dubbel komt
            status[naam] = (False, False)   # (betaald, aanwezig) start op False
            print(f"{naam} is aangemeld.")


# --- Optie 2 ---
def bekijk_aanmeldingen():
    """Print alle aangemelde namen, één per regel."""
    print("\nAangemelde personen:")
    if len(aanmeldingen) == 0:
        print("(nog geen aanmeldingen)")
    else:
        for naam in aanmeldingen:
            print(naam)


# --- Optie 3 ---
def voeg_nummer_toe():
    """Vraag titel en artiest en zet het nummer onderaan de playlist."""
    titel = input("Titel van het nummer: ").strip()
    artiest = input("Artiest van het nummer: ").strip()

    # In de list staat een tuple met (artiest, titel)
    playlist.append((artiest, titel))
    print(f"'{titel}' van {artiest} is toegevoegd aan de playlist.")


# --- Optie 4 ---
def bekijk_playlist():
    """Print de hele playlist in volgorde."""
    print("\nPlaylist:")
    if len(playlist) == 0:
        print("(de playlist is nog leeg)")
    else:
        for nummer in playlist:
            artiest, titel = nummer
            print(f"{titel} - {artiest}")


# --- Optie 5 ---
def verwerk_betaling():
    """Zet 'betaald' op True voor een aangemelde persoon."""
    naam = input("Voor wie is er betaald? ").strip()

    if naam not in aanmeldingen:
        print(f"{naam} is niet aangemeld, de betaling kan niet worden verwerkt.")
        return

    betaald, aanwezig = status[naam]
    status[naam] = (True, aanwezig)   # tuples zijn niet aanpasbaar: vervang de tuple
    print(f"Betaling van {naam} is verwerkt.")


# --- Optie 6 ---
def verwerk_aanwezigheid():
    """Zet 'aanwezig' op True voor een aangemelde persoon."""
    naam = input("Wie is er aangekomen op het feest? ").strip()

    if naam not in aanmeldingen:
        print(f"{naam} is niet aangemeld, de aanwezigheid kan niet worden verwerkt.")
        return

    betaald, aanwezig = status[naam]
    status[naam] = (betaald, True)    # vervang de tuple met de nieuwe waarde
    print(f"{naam} is aangemeld als aanwezig.")


# --- Optie 7 ---
def bekijk_status():
    """Laat zien of iemand aangemeld, betaald en aanwezig is."""
    naam = input("Van wie wil je de status zien? ").strip()

    if naam not in aanmeldingen:
        print(f"{naam} is niet aangemeld.")
    else:
        betaald, aanwezig = status[naam]
        print(f"{naam} is aangemeld.")
        print(f"Betaald: {betaald}")
        print(f"Aanwezig: {aanwezig}")


# --- Hoofdprogramma: blijf het menu tonen tot de gebruiker stopt ---
while True:
    keuze = toon_menu()

    match keuze:
        case "1":
            registreer_aanmeldingen()
        case "2":
            bekijk_aanmeldingen()
        case "3":
            voeg_nummer_toe()
        case "4":
            bekijk_playlist()
        case "5":
            verwerk_betaling()
        case "6":
            verwerk_aanwezigheid()
        case "7":
            bekijk_status()
        case "8":
            print("Einde programma. Tot ziens!")
            break
        case _:
            print("Ongeldige input. Kies een nummer van 1 tot 8.")
