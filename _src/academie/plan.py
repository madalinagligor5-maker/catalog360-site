"""Planul personalizat de pregătire (31 de săptămâni, 7 dec. 2026 – 11 iul. 2027; proba scrisă: 14 iul. 2027).
Fiecare sarcină: (text, link, minute). Gândit pentru ADHD: sarcini mici, concrete, cu link direct."""
import datetime

START = datetime.date(2026, 12, 7)
EXAMEN = "2027-07-14"

FAZE = [
    ("Faza 1 · Fundația: logica și Python de bază", "Săpt. 1–7", "Înveți să urmărești un program pas cu pas și primele tipare. Fără presiune pe viteză."),
    ("Faza 2 · Python complet + primele probleme de examen", "Săpt. 8–12", "Subprogram, fișiere, matrice – exact ce cere Subiectul al II-lea. Metodica începe în paralel, ca pauză activă."),
    ("Faza 3 · Algoritmi + prezentări (Subiectul I)", "Săpt. 13–19", "Fiecare algoritm învățat devine o prezentare scrisă pe structura baremului."),
    ("Faza 4 · Restul programei + simulări", "Săpt. 20–25", "Modelul oficial pe timp, apoi cele trei simulări, plus capitolele de TIC, baze de date și învățare automată."),
    ("Faza 5 · Consolidare și liniște", "Săpt. 26–31", "Refaci ce a ieșit slab, repeți modelul oficial fără ajutor, reduci treptat volumul înainte de examen."),
]

L = lambda pag, ancora="": pag + (("#" + ancora) if ancora else "")

SAPT = [
    # Faza 1
    (0, "Pornire și diagnostic", [("Citește modelul oficial 2027 (doar citește, fără să rezolvi)", L("simulari"), 20), ("Atelier de logică, lecția 1 – urmărirea pas cu pas", L("logica", "x1"), 25), ("Atelier de logică, lecția 2 – metoda în 5 pași", L("logica", "x2"), 25), ("Primii pași, lecțiile 1–3 (câte una pe zi, 15 min)", L("start", "s1"), 45), ("Primii pași, lecțiile 4–5", L("start", "s4"), 30), ("Alege ora fixă de studiu și scrie-o pe un bilet lângă birou", "", 5)]),
    (0, "Primele tipare", [("Atelier, lecția 3 – numărare, sumă, produs", L("logica", "x3"), 25), ("Primii pași, lecțiile 6–8", L("start", "s6"), 45), ("Atelier, lecția 4 – minim și maxim", L("logica", "x4"), 25), ("Primii pași, lecțiile 9–10", L("start", "s9"), 30), ("Test: 10 întrebări, secțiunea Python", L("teste"), 10)]),
    (0, "Săptămână ușoară (sărbători)", [("Atelier, lecția 5 – căutare și verificare", L("logica", "x5"), 25), ("Primii pași, lecțiile 11–12", L("start", "s11"), 30), ("Python, lecțiile 0–2 (recapitulare + expresii)", L("python", "l0"), 40), ("Refă 2 tabele de urmărire greșite anterior", L("logica"), 15)]),
    (0, "Cifre și while", [("Atelier, lecția 6 – cifrele unui număr", L("logica", "x6"), 25), ("Python, lecțiile 3–5 – if, for, while (aprofundare)", L("python", "l3"), 60), ("Recapitulare: 1 exercițiu din fiecare lecție parcursă, fără să te uiți la soluție", L("python"), 30)]),
    (0, "Frecvențe și șiruri", [("Atelier, lecția 7 – frecvențe", L("logica", "x7"), 25), ("Python, lecția 6 – șiruri de caractere", L("python", "l6"), 40), ("Metodică, lecția 1 – curriculumul (pauză activă)", L("metodica", "m1"), 25)]),
    (0, "Secvențe și liste", [("Atelier, lecția 8 – vecini și secvențe", L("logica", "x8"), 25), ("Python, lecția 7 – liste", L("python", "l7"), 40), ("Metodică, lecția 2 – competențe", L("metodica", "m2"), 25)]),
    (0, "Doi indici și dicționare", [("Atelier, lecția 9 – doi indici, interclasare", L("logica", "x9"), 25), ("Python, lecția 8 – tupluri, mulțimi, dicționare", L("python", "l8"), 40), ("Metodică, lecția 3 – standarde și Bloom", L("metodica", "m3"), 25), ("Test: 15 întrebări, Atelier + Python", L("teste"), 15)]),
    # Faza 2
    (1, "Subprograme (Subiectul II.1)", [("Atelier, lecția 10 – subprogramul ca la examen", L("logica", "x10"), 30), ("Python, lecția 9 – funcții, recursivitate", L("python", "l9"), 40), ("Culegere, capitolul 1 – 3 probleme, mod examen", L("culegere", "g1"), 45), ("Metodică, lecția 4 – planificarea", L("metodica", "m4"), 25)]),
    (1, "Fișiere (Subiectul II.2)", [("Atelier, lecția 11 – fișier + eficiență + justificare", L("logica", "x11"), 30), ("Python, lecția 10 – fișiere text", L("python", "l10"), 35), ("Culegere, capitolul 2 – 3 probleme", L("culegere", "g2"), 45), ("Metodică, lecția 5 – proiectul de lecție", L("metodica", "m5"), 30)]),
    (1, "Matrice și recursivitate", [("Atelier, lecția 12 – recursivitate pas cu pas", L("logica", "x12"), 25), ("Python, lecția 11 – matrice", L("python", "l11"), 35), ("Culegere, capitolul 3 – 3 probleme", L("culegere", "g3"), 45), ("Metodică, lecția 6 – momentele lecției", L("metodica", "m6"), 25)]),
    (1, "Excepții, algoritmi, primele prezentări", [("Python, lecțiile 12 și 13", L("python", "l12"), 50), ("Culegere, capitolul 4 – 3 probleme", L("culegere", "g4"), 45), ("Prezentări, lecția 0 – cum scrii o prezentare", L("prezentari", "p0"), 20), ("Prezentare TIC: procesorul (citește modelul, apoi scrie tema propusă)", L("prezentari", "t1"), 30), ("Metodică, lecția 7 – strategii", L("metodica", "m7"), 25)]),
    (1, "POO, tkinter, simulare de practică", [("Python, lecțiile 14 și 15", L("python", "l14"), 50), ("Python, lecția 16 – simulare pe timp", L("python", "l16"), 60), ("Culegere, capitolul 6 – fișiere, 3 probleme", L("culegere", "g6"), 45), ("Metodică, lecția 8 – metode activ-participative", L("metodica", "m8"), 25)]),
    # Faza 3
    (2, "Complexitate și Divide et impera", [("Algoritmi, lecțiile 1 și 2", L("algoritmi", "a1"), 60), ("Prezentare: generarea permutărilor (citește + scrie tema propusă)", L("prezentari", "p1"), 40), ("Metodică, lecția 9 – mijloace și resurse digitale", L("metodica", "m9"), 25), ("Test: 15 întrebări, Algoritmi", L("teste"), 15)]),
    (2, "Greedy și backtracking", [("Algoritmi, lecțiile 3 și 4", L("algoritmi", "a3"), 60), ("Prezentare: submulțimi", L("prezentari", "p2"), 35), ("Prezentare: greedy – spectacole", L("prezentari", "p8"), 35), ("Metodică, lecția 10 – evaluarea", L("metodica", "m10"), 25)]),
    (2, "Programare dinamică", [("Algoritmi, lecția 5", L("algoritmi", "a5"), 45), ("Prezentare: subșir crescător maximal", L("prezentari", "p9"), 35), ("Metodică, lecția 11 – itemi (foarte important pentru Subiectul III)", L("metodica", "m11"), 35), ("Culegere, capitolul 7 – 3 probleme", L("culegere", "g7"), 45)]),
    (2, "Structuri liniare, sortări, Euclid", [("Algoritmi, lecția 6 – stive, cozi, liste", L("algoritmi", "a6"), 40), ("Prezentări: sortări + Euclid/ciur", L("prezentari", "p3"), 50), ("Metodică, lecția 12 – notarea", L("metodica", "m12"), 25), ("Culegere, capitolul 5 – 3 probleme", L("culegere", "g5"), 40)]),
    (2, "Grafuri și parcurgeri", [("Algoritmi, lecțiile 7 și 8", L("algoritmi", "a7"), 60), ("Prezentare: BFS", L("prezentari", "p5"), 35), ("Prezentare TIC: sistemul de operare", L("prezentari", "t2"), 30)]),
    (2, "Drumuri minime și APM", [("Algoritmi, lecțiile 9 și 10", L("algoritmi", "a9"), 60), ("Prezentări: Roy-Floyd, Kruskal", L("prezentari", "p6"), 60), ("Metodică, lecția 13 – inter/transdisciplinar", L("metodica", "m13"), 25)]),
    (2, "Arbori, criptare + subiectul de metodică", [("Algoritmi, lecțiile 11 și 12", L("algoritmi", "a11"), 60), ("Metodică, lecția 14 – cum rezolvi subiectul", L("metodica", "m14"), 30), ("Prezentare TIC: rețele", L("prezentari", "t3"), 30)]),
    # Faza 4
    (3, "Modelul oficial pe timp", [("Simulare: modelul oficial 2027 – 4 ore, fără ajutor (poți împărți în 2 zile: Subiectul I+II, apoi III)", L("simulari"), 240), ("Corectează după barem și notează 3 lucruri de refăcut", L("simulari"), 40), ("Prezentare TIC: securitate cibernetică", L("prezentari", "t4"), 30)]),
    (3, "Societate digitală și conținuturi digitale", [("Programa, capitolul 8 – societate digitală", L("programa", "c8"), 40), ("Programa, capitolul 9 – conținuturi digitale", L("programa", "c9"), 45), ("Prezentare TIC: pagini web", L("prezentari", "t6"), 30), ("Culegere, capitolul 8 – 2 probleme", L("culegere", "g8"), 40)]),
    (3, "Sisteme de calcul și baze de date", [("Programa, capitolul 10 – sisteme de calcul, rețele", L("programa", "c10"), 45), ("Programa, capitolul 6 – baze de date", L("programa", "c6"), 45), ("Prezentare TIC: baze de date", L("prezentari", "t5"), 30)]),
    (3, "Învățare automată + Simularea 1", [("Învățare automată: lecțiile 1–5 (concepte, regresii)", L("ml", "n1"), 45), ("Învățare automată: lecțiile 6–10 (KNN, K-means, arbori, perceptron, evaluare)", L("ml", "n6"), 45), ("Simularea 1 – pe timp", L("simulari"), 240), ("Corectare după barem", L("simulari"), 40)]),
    (3, "Simularea 2", [("Simularea 2 – pe timp", L("simulari"), 240), ("Corectare și refacerea a 2 itemi slabi", L("simulari"), 60), ("Culegere, capitolul 9 – POO, 2 probleme", L("culegere", "g9"), 40), ("Prezentări TIC: dispozitive de ieșire, placa de bază, IoT", L("prezentari", "t7"), 45)]),
    (3, "Simularea 3", [("Simularea 3 – pe timp", L("simulari"), 240), ("Corectare; refă 3 aplicații de metodică ratate", L("metodica"), 60), ("Metodică pe extrase reale (lecția 15)", L("metodica", "m15"), 45)]),
    # Faza 5
    (4, "Reparații țintite", [("Test general, 30 de întrebări – vezi secțiunile cu scor mic", L("teste"), 25), ("Reia lecțiile cu scor sub 70%", "", 90), ("Culegere: 5 probleme în mod examen", L("culegere"), 75), ("Prezentări TIC: robotică, procesor de text, prezentări digitale", L("prezentari", "t10"), 45)]),
    (4, "Modelul oficial, a doua oară", [("Refă integral modelul oficial, fără să te uiți la rezolvare", L("simulari"), 240), ("Scrie din memorie 3 prezentări de algoritm (doar scheletul + exemplul)", L("prezentari"), 60)]),
    (4, "Viteză", [("Culegere: 8 probleme, câte 20 de minute fiecare", L("culegere"), 160), ("Test general, 50 de întrebări", L("teste"), 35), ("Prezentări TIC: multimedia, interfețe, colaborare online", L("prezentari", "t13"), 45)]),
    (4, "Simulare compusă", [("Compune o simulare: I.1 din Simularea 2, I.2 din Simularea 3, II din Simularea 1, III din Simularea 2 – pe timp", L("simulari"), 240), ("Recitește schemele de metodică (itemi, strategii, evaluare)", L("metodica"), 40), ("Prezentări TIC: servicii digitale, căutarea informației, inteligența artificială", L("prezentari", "t16"), 45)]),
    (4, "Recapitulare ușoară", [("Recitește prezentările-model (fără să scrii)", L("prezentari"), 40), ("Atelier: refă 5 tabele de urmărire, la alegere", L("logica"), 25), ("O simulare scurtă: doar Subiectul al II-lea", L("simulari"), 60)]),
    (4, "Săptămâna examenului: nimic nou", [("30 de minute pe zi: șabloanele din Atelier și structura prezentărilor", L("logica"), 30), ("Pregătește actele, drumul, apa, pixurile; somn regulat", "", 15), ("Plimbare zilnică; fără maratoane de învățat", "", 30)]),
]


def construieste():
    sapt = []
    for i, (faza, titlu, sarcini) in enumerate(SAPT):
        d0 = START + datetime.timedelta(days=7 * i)
        d1 = d0 + datetime.timedelta(days=6)
        sapt.append({"f": faza, "t": titlu, "d0": d0.isoformat(), "d1": d1.isoformat(),
                     "s": [{"x": x, "u": u, "m": m} for x, u, m in sarcini]})
    return {"faze": [{"t": a, "p": b, "d": c} for a, b, c in FAZE], "sapt": sapt, "examen": EXAMEN}
