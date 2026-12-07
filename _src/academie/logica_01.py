from util import C, CO, T, P

LECTII = []

ADHD = """<div class="note"><b>Cum lucrezi aici (10–15 minute pe lecție):</b> o singură idee pe lecție. Citește „Semne”, apoi șablonul, apoi fă <b>întâi tabelul de urmărire</b> (cu pixul pe hârtie, apoi îl completezi aici), apoi puzzle-ul, abia apoi problema. Dacă te pierzi, revino la tabel: logica „sare” atunci când încercăm să ținem totul în minte – pe hârtie nu sare.</div>"""


def trace(titlu, enunt, cod, coloane, trace_cod, intrare="", lang="python", nivel="pas cu pas"):
    return dict(tip="trace", titlu=titlu, enunt=enunt, cod=cod, coloane=coloane, trace_cod=trace_cod, intrare=intrare, lang=lang, nivel=nivel)


def puzzle(titlu, enunt, linii, verif_intrare=None, verif_iesire=None):
    return dict(tip="parsons", titlu=titlu, enunt=enunt, linii=linii, verif_intrare=verif_intrare, verif_iesire=verif_iesire)


LECTII.append(dict(
    id="x1", nr="1", scurt="Cum citești un program", titlu="Cum citești un program: urmărirea pas cu pas",
    programa="Fundament pentru toate capitolele de programare (programa cap. 2: algoritm, reprezentare, testare)",
    obiective=["să „execuți” un program pe hârtie, linie cu linie", "să ții evidența variabilelor într-un tabel, nu în minte", "să găsești singur(ă) unde greșește un program"],
    teorie=ADHD + f"""
<h3>Variabila = o cutie cu o etichetă</h3>
<p>O atribuire <code>x = x + 1</code> nu este o ecuație. Se citește de la dreapta la stânga: <b>1)</b> calculez partea din dreapta cu valorile de <em>acum</em>; <b>2)</b> pun rezultatul în cutia din stânga (valoarea veche dispare).</p>
<h3>Tabelul de urmărire – unealta ta principală</h3>
<p>Fă un tabel cu o coloană pentru fiecare variabilă. Execută programul linie cu linie și scrie un rând nou <b>de fiecare dată când trece printr-un punct fix</b> (de obicei la sfârșitul fiecărei iterații). Nu sări pași „pentru că e evident” – acolo se ascund greșelile.</p>
{CO('''n = 2026
s = 0
while n > 0:
    s = s + n % 10     # adaug ultima cifră
    n = n // 10        # tai ultima cifră
    print(n, s)        # un rând din tabel''')}
<p><b>Regula de aur:</b> la fiecare pas schimbă <em>o singură</em> valoare în tabel, citind exact ce scrie pe linie. Când rezultatul te surprinde, tabelul îți arată pasul exact unde ai „sărit”.</p>
""",
    exercitii=[
        trace("Interschimbare cu trei pahare", "<p>Completează valorile lui a, b, aux după fiecare dintre ultimele trei linii (rândul 1 = după <code>aux = a</code>).</p>",
              "a = 5\nb = 8\naux = a\na = b\nb = aux", ["a", "b", "aux"],
              "a = 5; b = 8\naux = a; print(a, b, aux)\na = b; print(a, b, aux)\nb = aux; print(a, b, aux)",
              nivel="ușor"),
        trace("Suma cifrelor", "<p>Completează n și s după fiecare iterație a buclei, pentru n = 4072.</p>",
              "n = 4072\ns = 0\nwhile n > 0:\n    s = s + n % 10\n    n = n // 10", ["n", "s"],
              "n=4072; s=0\nwhile n > 0:\n    s = s + n % 10\n    n = n // 10\n    print(n, s)"),
        trace("Ce face bucla asta?", "<p>Completează i și p după fiecare iterație. Apoi răspunde în gând: ce calculează p?</p>",
              "p = 1\nfor i in range(1, 6):\n    p = p * 2", ["i", "p"],
              "p = 1\nfor i in range(1, 6):\n    p = p * 2\n    print(i, p)"),
        puzzle("Primul program, în ordine", "<p>Ordonează liniile astfel încât programul să citească două numere și să afișeze suma, apoi produsul.</p>",
               "a = int(input())\nb = int(input())\ns = a + b\np = a * b\nprint(s)\nprint(p)", "3\n4\n", "7\n12"),
    ],
    quiz=[("Ce valoare are x după <code>x = 3</code> urmat de <code>x = x * 2 + x</code>?", ["6", "9", "3", "12"], 1, "Dreapta se calculează cu valoarea veche: 3 * 2 + 3 = 9."),
          ("Când adaugi un rând nou în tabelul de urmărire?", ["la fiecare caracter", "la un punct fix, de obicei la sfârșitul fiecărei iterații", "doar la final", "doar când apare print"], 1, "Un punct fix ales îți dă un ritm clar."),
          ("Ce faci când rezultatul unui program te surprinde?", ["rescrii tot programul", "cauți pasul din tabel unde valorile nu mai corespund", "schimbi aleator semnele", "adaugi mai multe print-uri peste tot"], 1, "Tabelul arată exact unde apare diferența.")],
))

LECTII.append(dict(
    id="x2", nr="2", scurt="Metoda în 5 pași", titlu="Metoda în 5 pași pentru orice problemă",
    programa="Programa cap. 2: etape ale elaborării unui program, gândire computațională",
    obiective=["un traseu fix de la enunț la program", "să nu începi cu codul", "să verifici cu teste mici înainte de a preda"],
    teorie=ADHD + f"""
<ol>
<li><b>Înțeleg</b> – subliniez: ce primesc (date de intrare), ce dau (date de ieșire), ce condiții există. Scriu un exemplu mic, cu răspunsul lui.</li>
<li><b>Rezolv de mână</b> exemplul și notez <em>ce am făcut</em> („am luat fiecare număr și…”).</li>
<li><b>Recunosc tiparul</b> – numărare? maxim? căutare? cifre? frecvențe? (lecțiile următoare). 90% din probleme sunt 1–3 tipare lipite.</li>
<li><b>Scriu pași în română / pseudocod</b> – fără sintaxă.</li>
<li><b>Traduc în cod și testez</b> pe: exemplul din enunț, un caz limită (0, un element, toate egale), un caz „ciudat” (fără soluție).</li></ol>
<h3>Exemplu complet</h3>
<p><b>Enunț:</b> se citesc n numere; afișați media celor pozitive sau „nu exista”.</p>
<p>1) intrare: n și n numere; ieșire: o medie sau un mesaj. Exemplu: 4 numere: 3 -2 5 0 → media lui 3 și 5 = 4.0. 2) De mână: am adunat doar pozitivele și le-am numărat. 3) Tipar: <b>sumă + numărare cu condiție</b>. 4) Pași: s ← 0, k ← 0; pentru fiecare x: dacă x &gt; 0 atunci s ← s + x, k ← k + 1; la final, dacă k = 0 „nu exista”, altfel s / k. 5) Cod:</p>
{C('''n = int(input())
v = list(map(int, input().split()))
s = k = 0
for x in v:
    if x > 0:
        s += x
        k += 1
print(s / k if k > 0 else "nu exista")''')}
<div class="note warn"><b>Capcana ADHD:</b> impulsul de a scrie direct cod. Pune-ți o regulă: nicio linie de cod până nu ai exemplul rezolvat de mână (pasul 2). Durează 2 minute și economisește 20.</div>
""",
    exercitii=[
        puzzle("Media pozitivelor", "<p>Ordonează programul din exemplul de mai sus.</p>",
               "n = int(input())\nv = list(map(int, input().split()))\ns = k = 0\nfor x in v:\n    if x > 0:\n        s += x\n        k += 1\nprint(s / k if k > 0 else \"nu exista\")", "4\n3 -2 5 0\n", "4.0"),
        P("Câte sunt între a și b", "ușor", "Se citesc a, b și apoi n numere (pe linia a doua: n, pe a treia: numerele). Afișează câte numere sunt în intervalul închis [a, b]. Aplică cei 5 pași: scrie întâi exemplul de mână.",
          "a, b = map(int, input().split())\nn = int(input())\nv = list(map(int, input().split()))\nk = 0\nfor x in v:\n    if a <= x <= b:\n        k += 1\nprint(k)",
          "3 7\n5\n1 3 9 7 4", "0 0\n3\n0 0 1", "10 20\n2\n1 2"),
        P("Media notelor de trecere", "ușor", "Pe prima linie n, pe a doua n note (1–10). Afișează media notelor de cel puțin 5, cu 2 zecimale, sau <code>nu exista</code>.",
          "n = int(input())\nv = list(map(int, input().split()))\ns = k = 0\nfor x in v:\n    if x >= 5:\n        s += x\n        k += 1\nprint(f'{s / k:.2f}' if k else 'nu exista')",
          "5\n4 9 10 3 6", "2\n1 2", "1\n5"),
    ],
    quiz=[("Care este primul pas al metodei?", ["scriu codul", "înțeleg enunțul și fac un exemplu mic", "caut pe internet", "aleg limbajul"], 1, "Fără exemplu nu știi ce trebuie să obții."),
          ("Ce teste faci înainte de a preda?", ["doar exemplul din enunț", "exemplul, un caz limită și un caz fără soluție", "niciunul", "doar date mari"], 1, "Cazurile limită prind majoritatea greșelilor."),
          ("„Media celor pozitive” combină tiparele:", ["maxim + căutare", "sumă + numărare cu condiție", "cifre + frecvențe", "doi indici"], 1, "Suma și numărul lor, apoi împărțirea.")],
))

LECTII.append(dict(
    id="x3", nr="3", scurt="Tipar: numărare, sumă, produs", titlu="Tiparul 1: NUMĂRARE, SUMĂ, PRODUS (cu condiție)",
    programa="Programa cap. 3 (*): algoritmi de bază pentru prelucrarea seriilor de valori",
    obiective=["să recunoști tiparul din cuvintele enunțului", "inițializarea corectă (0 pentru sumă/numărare, 1 pentru produs)", "condiția pusă în locul potrivit"],
    teorie=ADHD + """
<p><b>Semne în enunț:</b> „câte…”, „suma…”, „produsul…”, „media…”, „numărul de elemente care…”.</p>"""
    + C('''rezultat = 0                 # 0 pentru sumă/numărare, 1 pentru produs
for x in valori:
    if conditie(x):          # dacă se cer doar anumite valori
        rezultat = rezultat + x      # sumă   (numărare: + 1; produs: * x)
print(rezultat)''', "șablon") + """
<p><b>Greșeli tipice:</b> inițializarea în interiorul buclei (se resetează la fiecare pas); produs inițializat cu 0 (rămâne 0); media calculată cu numărul total, nu cu numărul celor selectate.</p>""",
    exercitii=[
        trace("Numărarea pozitivelor", "<p>Completează x și k după fiecare iterație.</p>", "k = 0\nfor x in [4, -1, 0, 7, -3]:\n    if x > 0:\n        k = k + 1", ["x", "k"],
              "k = 0\nfor x in [4, -1, 0, 7, -3]:\n    if x > 0:\n        k = k + 1\n    print(x, k)"),
        trace("Produsul imparelor", "<p>Completează x și p după fiecare iterație.</p>", "p = 1\nfor x in [3, 2, 5, 4]:\n    if x % 2 == 1:\n        p = p * x", ["x", "p"],
              "p = 1\nfor x in [3, 2, 5, 4]:\n    if x % 2 == 1:\n        p = p * x\n    print(x, p)"),
        puzzle("Suma multiplilor lui 3", "<p>Programul citește n și n numere și afișează suma celor divizibile cu 3.</p>",
               "n = int(input())\nv = list(map(int, input().split()))\ns = 0\nfor x in v:\n    if x % 3 == 0:\n        s = s + x\nprint(s)", "5\n3 4 6 7 9\n", "18"),
        P("Câte cifre pare", "ușor", "Pe prima linie n, pe a doua n numere naturale de o cifră. Afișează câte sunt pare și suma celor impare, separate prin spațiu.",
          "n = int(input())\nv = list(map(int, input().split()))\nk = s = 0\nfor x in v:\n    if x % 2 == 0:\n        k += 1\n    else:\n        s += x\nprint(k, s)", "6\n1 2 3 4 5 0", "1\n7", "3\n2 4 6"),
        P("Produsul elementelor nenule", "mediu", "Pe prima linie n, pe a doua n numere întregi. Afișează produsul elementelor nenule; dacă toate sunt 0, afișează <code>0</code>.",
          "n = int(input())\nv = list(map(int, input().split()))\np, gasit = 1, False\nfor x in v:\n    if x != 0:\n        p *= x\n        gasit = True\nprint(p if gasit else 0)", "4\n2 0 -3 5", "3\n0 0 0", "1\n-7"),
    ],
    quiz=[("Cu ce inițializezi un produs?", ["0", "1", "primul element", "-1"], 1, "1 este elementul neutru al înmulțirii."),
          ("„Câte numere sunt pare?” este tiparul:", ["numărare cu condiție", "maxim", "căutare", "cifre"], 0, "Contor + condiție."),
          ("Ce se întâmplă dacă scrii <code>s = 0</code> în interiorul buclei?", ["nimic", "suma se resetează la fiecare pas", "eroare", "suma se dublează"], 1, "Inițializarea se face o singură dată, înainte de buclă.")],
))

LECTII.append(dict(
    id="x4", nr="4", scurt="Tipar: minim și maxim", titlu="Tiparul 2: MINIM / MAXIM (și poziția lui)",
    programa="Programa cap. 3 (*): serii de valori",
    obiective=["inițializarea cu primul element", "păstrarea primei sau ultimei poziții la egalitate (< vs <=)", "maxim cu condiție"],
    teorie=ADHD + """<p><b>Semne:</b> „cel mai mare/mic”, „primul/ultimul cu valoarea maximă”, „poziția”, „cea mai lungă/scurtă”.</p>"""
    + C('''mx = v[0]; poz = 0          # NU cu 0 – valorile pot fi negative
for i in range(1, len(v)):
    if v[i] > mx:            # >  păstrează PRIMA poziție la egalitate
        mx = v[i]            # >= ar păstra ULTIMA poziție
        poz = i''', "șablon") + """
<p><b>Maxim cu condiție</b> (de ex. „cel mai mare număr par”): nu poți porni de la v[0] (poate fi impar) – pornești de la o valoare „inexistentă” (<code>None</code>) și verifici: <code>if x % 2 == 0 and (mx is None or x &gt; mx)</code>.</p>""",
    exercitii=[
        trace("Maximul și poziția", "<p>Completează i, mx, poz după fiecare iterație (i de la 1).</p>", "v = [3, 8, 2, 8, 5]\nmx = v[0]; poz = 0\nfor i in range(1, 5):\n    if v[i] > mx:\n        mx = v[i]; poz = i", ["i", "mx", "poz"],
              "v = [3, 8, 2, 8, 5]\nmx = v[0]; poz = 0\nfor i in range(1, 5):\n    if v[i] > mx:\n        mx = v[i]; poz = i\n    print(i, mx, poz)"),
        trace("Același cod, cu >=", "<p>Aceeași listă, dar condiția este <code>v[i] &gt;= mx</code>. Ce se schimbă?</p>", "v = [3, 8, 2, 8, 5]\nmx = v[0]; poz = 0\nfor i in range(1, 5):\n    if v[i] >= mx:\n        mx = v[i]; poz = i", ["i", "mx", "poz"],
              "v = [3, 8, 2, 8, 5]\nmx = v[0]; poz = 0\nfor i in range(1, 5):\n    if v[i] >= mx:\n        mx = v[i]; poz = i\n    print(i, mx, poz)"),
        puzzle("Cel mai mare număr par", "<p>Afișează cel mai mare număr par din listă sau <code>nu exista</code>.</p>",
               "v = list(map(int, input().split()))\nmx = None\nfor x in v:\n    if x % 2 == 0 and (mx is None or x > mx):\n        mx = x\nprint(mx if mx is not None else 'nu exista')", "3 8 5 12 7\n", "12"),
        P("Ultima poziție a minimului", "ușor", "Pe o linie, numere întregi. Afișează valoarea minimă și <strong>ultima</strong> poziție (de la 1) pe care apare.",
          "v = list(map(int, input().split()))\nmn, poz = v[0], 1\nfor i in range(1, len(v)):\n    if v[i] <= mn:\n        mn, poz = v[i], i + 1\nprint(mn, poz)", "4 1 7 1 9", "5", "-3 -3 -3"),
        P("Cea mai mare diferență între vecini", "mediu", "Pe o linie, cel puțin două numere întregi. Afișează cea mai mare diferență, în valoare absolută, dintre două elemente alăturate, și poziția (de la 1) a primului element al perechii (prima, la egalitate).",
          "v = list(map(int, input().split()))\nbest, poz = abs(v[1] - v[0]), 1\nfor i in range(1, len(v) - 1):\n    d = abs(v[i + 1] - v[i])\n    if d > best:\n        best, poz = d, i + 1\nprint(best, poz)", "3 10 4 4 12", "1 1", "5 -5 5"),
    ],
    quiz=[("De ce nu inițializezi maximul cu 0?", ["e mai lent", "toate valorile pot fi negative", "Python nu permite", "nu contează"], 1, "Pentru [-5, -2] ai obține 0, care nici nu e în listă."),
          ("Ce condiție păstrează ULTIMA poziție a maximului?", ["v[i] > mx", "v[i] >= mx", "v[i] < mx", "v[i] == mx"], 1, "Egalitatea actualizează poziția."),
          ("Pentru „cel mai mic număr impar”, cum pornești?", ["mn = v[0]", "mn = 0", "mn = None și verifici la fiecare impar", "mn = 10"], 2, "Primul element poate să nu fie impar.")],
))

LECTII.append(dict(
    id="x5", nr="5", scurt="Tipar: căutare și verificare", titlu="Tiparul 3: CĂUTARE și VERIFICARE („există?”, „toate?”)",
    programa="Programa cap. 3 (*): serii de valori; cap. 2: structuri fundamentale",
    obiective=["variabila-fanion (True/False)", "„există” = căutăm un exemplu; „toate” = căutăm un contraexemplu", "oprirea la prima găsire (break)"],
    teorie=ADHD + """<p><b>Semne:</b> „verificați dacă…”, „există…?”, „toate…?”, „este prim / palindrom / ordonat…?”, „prima poziție…”.</p>"""
    + C('''# EXISTĂ un element cu proprietatea P?        # TOATE elementele au proprietatea P?
gasit = False                                    ok = True
for x in v:                                      for x in v:
    if P(x):                                         if not P(x):        # un contraexemplu
        gasit = True                                     ok = False
        break                                            break
print("DA" if gasit else "NU")                   print("DA" if ok else "NU")''', "șablon") + """
<p><b>Truc:</b> „toate sunt P” este același lucru cu „nu există niciunul care să nu fie P”. Nu decide „DA” în interiorul buclei la primul element bun – decizia pentru „toate” se ia abia după buclă.</p>""",
    exercitii=[
        trace("Verificarea ordonării", "<p>Pentru v = [2, 5, 5, 9, 4, 10], completează i și ok după fiecare iterație (bucla se oprește la break).</p>",
              "v = [2, 5, 5, 9, 4, 10]\nok = True\nfor i in range(1, len(v)):\n    if v[i] < v[i - 1]:\n        ok = False\n        break", ["i", "ok"],
              "v = [2, 5, 5, 9, 4, 10]\nok = True\nfor i in range(1, len(v)):\n    if v[i] < v[i - 1]:\n        ok = False\n        print(i, ok)\n        break\n    print(i, ok)"),
        puzzle("Număr prim", "<p>Programul afișează DA dacă n este prim. Atenție la ordinea condițiilor.</p>",
               "n = int(input())\nprim = n >= 2\nd = 2\nwhile d * d <= n and prim:\n    if n % d == 0:\n        prim = False\n    d = d + 1\nprint('DA' if prim else 'NU')", "97\n", "DA"),
        P("Toate pare?", "ușor", "Pe o linie, numere întregi. Afișează <code>DA</code> dacă toate sunt pare, altfel <code>NU</code> și prima poziție (de la 1) a unui număr impar.",
          "v = list(map(int, input().split()))\nrez = 'DA'\nfor i in range(len(v)):\n    if v[i] % 2 != 0:\n        rez = 'NU ' + str(i + 1)\n        break\nprint(rez)", "2 4 7 8 9", "0 -2 6", "1"),
        P("Există o pereche de vecini egali?", "ușor", "Pe o linie, numere întregi. Afișează <code>DA</code> dacă există două elemente alăturate egale, altfel <code>NU</code>.",
          "v = list(map(int, input().split()))\ngasit = False\nfor i in range(1, len(v)):\n    if v[i] == v[i - 1]:\n        gasit = True\n        break\nprint('DA' if gasit else 'NU')", "1 2 2 3", "1 2 1", "5"),
    ],
    quiz=[("Pentru „toate elementele sunt pozitive”, cauți:", ["un element pozitiv", "un element care NU este pozitiv", "maximul", "suma"], 1, "Un singur contraexemplu e suficient pentru NU."),
          ("Ce valoare inițială are fanionul pentru „există”?", ["True", "False", "0", "None"], 1, "Presupui că nu există, până găsești."),
          ("De ce e greșit să afișezi „DA” în buclă, la primul element bun, pentru „toate”?", ["e prea lent", "următoarele elemente pot strica proprietatea", "nu e greșit", "Python nu permite"], 1, "Decizia pentru „toate” se ia după ce verifici tot.")],
))

LECTII.append(dict(
    id="x6", nr="6", scurt="Tipar: cifrele unui număr", titlu="Tiparul 4: CIFRE – extragere și construire de numere",
    programa="Programa cap. 3 (*): cifre ale unui număr",
    obiective=["extragerea cifrelor cu % 10 și // 10", "construirea oglinditului (r = r * 10 + c)", "construirea unui număr din cifrele selectate, în ordinea inițială (cu p = 1, 10, 100…)"],
    teorie=ADHD + C('''while n > 0:
    c = n % 10        # ultima cifră
    # ... prelucrez cifra c ...
    n = n // 10       # tai ultima cifră

# OGLINDIT:                       # CIFRELE SELECTATE, în ordinea din n:
r = 0                             r, p = 0, 1
while n > 0:                      while n > 0:
    r = r * 10 + n % 10               c = n % 10
    n //= 10                          if conditie(c):
                                          r = r + c * p
                                          p = p * 10
                                      n //= 10''', "șablon") + """
<p><b>De ce două formule?</b> Cifrele vin de la dreapta la stânga. <code>r * 10 + c</code> le pune <em>în dreapta</em> rezultatului (deci inversează ordinea); <code>c * p</code> le pune <em>în stânga</em> (deci păstrează ordinea). <b>Capcane:</b> n = 0 (bucla nu rulează); bucla „distruge” n – salvează o copie dacă mai ai nevoie de el.</p>""",
    exercitii=[
        trace("Oglinditul lui 3504", "<p>Completează n și r după fiecare iterație.</p>", "n = 3504\nr = 0\nwhile n > 0:\n    r = r * 10 + n % 10\n    n = n // 10", ["n", "r"],
              "n = 3504\nr = 0\nwhile n > 0:\n    r = r * 10 + n % 10\n    n = n // 10\n    print(n, r)"),
        trace("Cifrele impare, în ordine", "<p>Pentru n = 52381, completează c, r, p, n după fiecare iterație.</p>",
              "n = 52381\nr, p = 0, 1\nwhile n > 0:\n    c = n % 10\n    if c % 2 == 1:\n        r = r + c * p\n        p = p * 10\n    n = n // 10", ["c", "r", "p", "n"],
              "n = 52381\nr, p = 0, 1\nwhile n > 0:\n    c = n % 10\n    if c % 2 == 1:\n        r = r + c * p\n        p = p * 10\n    n = n // 10\n    print(c, r, p, n)"),
        puzzle("Palindrom", "<p>Afișează DA dacă n este palindrom.</p>",
               "n = int(input())\ncopie = n\nr = 0\nwhile n > 0:\n    r = r * 10 + n % 10\n    n = n // 10\nprint('DA' if r == copie else 'NU')", "12321\n", "DA"),
        P("Cifra maximă și de câte ori apare", "ușor", "Se citește n natural (poate fi 0). Afișează cifra maximă și numărul ei de apariții.",
          "n = int(input())\nif n == 0:\n    print(0, 1)\nelse:\n    mx, k = -1, 0\n    while n > 0:\n        c = n % 10\n        if c > mx:\n            mx, k = c, 1\n        elif c == mx:\n            k += 1\n        n //= 10\n    print(mx, k)", "39193", "0", "7"),
        P("Dublarea cifrelor pare", "mediu", "Se citește n natural. Afișează numărul obținut prin scrierea de două ori a fiecărei cifre pare (în ordinea din n). Exemplu: 2306 → 2230066.",
          "n = int(input())\nif n == 0:\n    print(0)\nelse:\n    r, p = 0, 1\n    while n > 0:\n        c = n % 10\n        r += c * p\n        p *= 10\n        if c % 2 == 0:\n            r += c * p\n            p *= 10\n        n //= 10\n    print(r)", "2306", "135", "0", "48"),
    ],
    quiz=[("Ce întoarce <code>4072 // 10</code>?", ["2", "407", "4072", "40"], 1, "Taie ultima cifră."),
          ("Cu ce formulă construiești oglinditul?", ["r = r + c * p", "r = r * 10 + c", "r = c * 10 + r", "r = r // 10"], 1, "Fiecare cifră nouă se pune în dreapta."),
          ("Câte iterații face bucla de cifre pentru n = 0?", ["1", "0", "10", "infinit"], 1, "Condiția n > 0 este falsă de la început.")],
))
