import secrets
import string

KISBETU = string.ascii_lowercase
NAGYBETU = string.ascii_uppercase
SZAM = string.digits
KULONLEGES = "!@#$%&*?+-_"


def hossz_bekerese():
    while True:
        szoveg = input("Jelszó hossza (Enter = 12): ").strip()
        if szoveg == "":
            return 12
        try:
            hossz = int(szoveg)
        except ValueError:
            print("Hiba: egész számot adj meg!")
            continue
        if hossz < 12:
            print("Hiba: legalább 12 karakter kell!")
        elif hossz > 128:
            print("Hiba: legfeljebb 128 karakter lehet!")
        else:
            return hossz


def igen_nem(kerdes):
    while True:
        valasz = input(kerdes + " (i/n): ").strip().lower()
        if valasz in ("i", "n"):
            return valasz == "i"
        print("Hiba: csak i vagy n lehet!")


def karakterkeszletek_bekerese():
    while True:
        keszletek = []
        if igen_nem("Kisbetű?"):
            keszletek.append(KISBETU)
        if igen_nem("Nagybetű?"):
            keszletek.append(NAGYBETU)
        if igen_nem("Szám?"):
            keszletek.append(SZAM)
        if igen_nem("Különleges karakter?"):
            keszletek.append(KULONLEGES)
        if keszletek:
            return keszletek
        print("Hiba: legalább egy készletet válassz!")


def jelszo_generalas(hossz, keszletek):
    if not keszletek:
        raise ValueError("Nincs karakterkészlet kiválasztva")
    if hossz < len(keszletek):
        raise ValueError("Túl rövid a jelszó a készletekhez képest")
    osszes = "".join(keszletek)
    karakterek = [secrets.choice(k) for k in keszletek]
    while len(karakterek) < hossz:
        karakterek.append(secrets.choice(osszes))
    secrets.SystemRandom().shuffle(karakterek)
    return "".join(karakterek)


def main():
    print("=== Jelszógeneráló ===")
    hossz = hossz_bekerese()
    keszletek = karakterkeszletek_bekerese()
    print("Jelszavad:", jelszo_generalas(hossz, keszletek))


if __name__ == "__main__":
    main()