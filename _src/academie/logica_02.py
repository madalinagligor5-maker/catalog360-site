from util import C, CO, T, P
from logica_01 import ADHD, trace, puzzle

LECTII = []

LECTII.append(dict(
    id="x7", nr="7", scurt="Tipar: frecvențe", titlu="Tiparul 5: FRECVENȚE (vector sau dicționar de apariții)",
    programa="Programa cap. 1 (*): listă de frecvențe, dicționar; cap. 3 (*): sortare cu listă de frecvențe",
    obiective=["când folosești o listă de frecvențe (valori mici) și când un dicționar", "„cea mai frecventă valoare”, „valori care nu apar”, „sortare prin numărare”", "de ce este eficient (o singură parcurgere)"],
    teorie=ADHD + """<p><b>Semne:</b> „de câte ori apare”, „cea mai frecventă”, „care nu apar”, „distincte”, valori dintr-un interval mic (cifre, note, numere de două cifre), „algoritm eficient”.</p>"""
    + C('''f = [0] * 10                 # câte o cutie pentru fiecare valoare posibilă 0..9
for x in v:
    f[x] = f[x] + 1          # „pun o bilă” în cutia lui x
# după o singură parcurgere știu totul despre apariții:
for val in range(10):
    if f[val] > 0:
        print(val, "apare de", f[val], "ori")''', "șablon") + """
<p>Pentru valori mari sau texte se folosește un dicționar: <code>f[x] = f.get(x, 0) + 1</code>. La Subiectul II.2, „vectorul de frecvență” este răspunsul clasic pentru „algoritm eficient”: timp liniar, memorie cât numărul de valori posibile.</p>""",
    exercitii=[
        trace("Lista de frecvențe", "<p>Pentru notele [7, 9, 7, 10, 9, 7], completează x, f[7], f[9], f[10] după fiecare iterație.</p>",
              "f = [0] * 11\nfor x in [7, 9, 7, 10, 9, 7]:\n    f[x] = f[x] + 1", ["x", "f[7]", "f[9]", "f[10]"],
              "f = [0] * 11\nfor x in [7, 9, 7, 10, 9, 7]:\n    f[x] = f[x] + 1\n    print(x, f[7], f[9], f[10])"),
        puzzle("Cifrele care nu apar", "<p>Afișează cifrele care nu apar în n (crescător).</p>",
               "n = int(input())\nf = [0] * 10\nif n == 0:\n    f[0] = 1\nwhile n > 0:\n    f[n % 10] += 1\n    n //= 10\nprint(*[c for c in range(10) if f[c] == 0])", "2026\n", "1 3 4 5 7 8 9"),
        P("Nota cea mai frecventă", "ușor", "Pe prima linie n, pe a doua n note (1–10). Afișează nota cea mai frecventă (cea mai mare, la egalitate) și frecvența ei.",
          "n = int(input())\nf = [0] * 11\nfor x in map(int, input().split()):\n    f[x] += 1\nbest = 10\nfor nota in range(10, 0, -1):\n    if f[nota] > f[best]:\n        best = nota\nprint(best, f[best])", "8\n7 9 10 7 5 9 7 8", "3\n4 5 6", "1\n10"),
        P("Sortare prin numărare", "mediu", "Pe prima linie n, pe a doua n numere din [0, 100]. Afișează-le sortate crescător folosind o listă de frecvențe (fără sort).",
          "n = int(input())\nf = [0] * 101\nfor x in map(int, input().split()):\n    f[x] += 1\nrez = []\nfor x in range(101):\n    rez += [x] * f[x]\nprint(*rez)", "6\n5 100 0 5 42 7", "1\n3"),
    ],
    quiz=[("Pentru note de la 1 la 10, câte cutii are lista de frecvențe dacă folosești direct nota ca indice?", ["10", "11 (indicii 0..10)", "100", "n"], 1, "Indicele 10 trebuie să existe."),
          ("Care este avantajul listei de frecvențe?", ["sortează orice tip de date", "o singură parcurgere a datelor, acces direct după valoare", "folosește memorie zero", "nu are"], 1, "Timp liniar."),
          ("Pentru cuvinte, în loc de listă de frecvențe folosești:", ["o mulțime", "un dicționar", "un tuplu", "un șir"], 1, "Cheia este cuvântul.")],
))

LECTII.append(dict(
    id="x8", nr="8", scurt="Tipar: vecini și secvențe", titlu="Tiparul 6: ELEMENTE VECINE și SECVENȚE (platou, crescătoare, cea mai lungă)",
    programa="Programa cap. 3 (*): serii de valori",
    obiective=["compararea fiecărui element cu cel anterior", "contorul curent + maximul (secvența cea mai lungă)", "unde actualizezi maximul ca să nu ratezi ultima secvență"],
    teorie=ADHD + """<p><b>Semne:</b> „consecutive”, „alăturate”, „secvență”, „cea mai lungă”, „platou”, „crescător”.</p>"""
    + C('''cur = best = 1
for i in range(1, len(v)):
    if v[i] > v[i - 1]:      # condiția de „continuare” a secvenței
        cur = cur + 1
    else:
        cur = 1              # secvența se rupe, încep una nouă
    if cur > best:           # verific la FIECARE pas (nu doar la rupere!)
        best = cur''', "șablon") + """<p><b>Capcana clasică:</b> dacă actualizezi <code>best</code> doar în ramura <code>else</code> (când secvența se rupe), pierzi cea mai lungă secvență dacă ea este chiar la final.</p>""",
    exercitii=[
        trace("Cea mai lungă secvență crescătoare", "<p>Pentru v = [1, 3, 5, 2, 4, 6, 8, 0], completează i, cur, best după fiecare iterație.</p>",
              "v = [1, 3, 5, 2, 4, 6, 8, 0]\ncur = best = 1\nfor i in range(1, len(v)):\n    if v[i] > v[i - 1]:\n        cur = cur + 1\n    else:\n        cur = 1\n    if cur > best:\n        best = cur", ["i", "cur", "best"],
              "v = [1, 3, 5, 2, 4, 6, 8, 0]\ncur = best = 1\nfor i in range(1, len(v)):\n    if v[i] > v[i - 1]:\n        cur = cur + 1\n    else:\n        cur = 1\n    if cur > best:\n        best = cur\n    print(i, cur, best)"),
        puzzle("Câte platouri", "<p>Afișează numărul de platouri (secvențe maximale de cel puțin două elemente egale).</p>",
               "v = list(map(int, input().split()))\nk = 0\nfor i in range(1, len(v)):\n    if v[i] == v[i - 1] and (i == 1 or v[i - 1] != v[i - 2]):\n        k += 1\nprint(k)", "1 1 2 3 3 3 4 1 1\n", "3"),
        P("Schimbări de semn", "ușor", "Pe o linie, numere întregi nenule. Afișează de câte ori două elemente alăturate au semne diferite.",
          "v = list(map(int, input().split()))\nk = 0\nfor i in range(1, len(v)):\n    if v[i] * v[i - 1] < 0:\n        k += 1\nprint(k)", "3 -1 -4 2 5 -6", "1 2 3", "-1"),
        P("Cea mai lungă secvență de pare", "mediu", "Pe o linie, numere naturale. Afișează lungimea celei mai lungi secvențe de elemente pare aflate pe poziții consecutive și poziția (de la 1) a primului ei element (prima, la egalitate; <code>0 0</code> dacă nu există).",
          "v = list(map(int, input().split()))\ncur = best = 0\nst = bst = 0\nfor i, x in enumerate(v):\n    if x % 2 == 0:\n        if cur == 0:\n            st = i + 1\n        cur += 1\n        if cur > best:\n            best, bst = cur, st\n    else:\n        cur = 0\nprint(best, bst)", "1 2 4 3 6 8 10 5", "1 3", "2 4", "0"),
    ],
    quiz=[("Unde actualizezi lungimea maximă?", ["doar când secvența se rupe", "la fiecare pas", "doar la final", "înainte de buclă"], 1, "Altfel pierzi secvența de la final."),
          ("„Elemente alăturate” înseamnă că lucrezi cu:", ["v[i] și v[i - 1]", "v[0] și v[n - 1]", "v[i] și v[2i]", "maximul și minimul"], 0, "Vecinul anterior."),
          ("Cu cât pornește lungimea secvenței curente pentru un șir nevid?", ["0", "1", "n", "-1"], 1, "Primul element formează o secvență de lungime 1.")],
))

LECTII.append(dict(
    id="x9", nr="9", scurt="Tipar: doi indici, interclasare", titlu="Tiparul 7: DOI INDICI și INTERCLASARE",
    programa="Programa cap. 3 (*): metode de prelucrare a listelor sortate – interclasare, căutare binară",
    obiective=["doi indici care avansează independent", "interclasarea a două liste sortate", "căutarea binară ca „doi indici care se apropie”"],
    teorie=ADHD + """<p><b>Semne:</b> „două liste sortate”, „reuniune/intersecție”, „ordonate crescător”, „pereche cu suma S”, „eficient” pe date sortate.</p>"""
    + C('''i = j = 0
c = []
while i < len(a) and j < len(b):     # cât timp ambele mai au elemente
    if a[i] <= b[j]:
        c.append(a[i]); i += 1       # avansez doar indicele din care am luat
    else:
        c.append(b[j]); j += 1
c = c + a[i:] + b[j:]                # una s-a terminat: copiez restul celeilalte''', "șablon"),
    exercitii=[
        trace("Interclasare pas cu pas", "<p>a = [2, 5, 9], b = [3, 4, 10]. Completează i, j și elementul adăugat după fiecare iterație a buclei while.</p>",
              "a = [2, 5, 9]; b = [3, 4, 10]\ni = j = 0; c = []\nwhile i < 3 and j < 3:\n    if a[i] <= b[j]:\n        c.append(a[i]); i += 1\n    else:\n        c.append(b[j]); j += 1", ["i", "j", "adăugat"],
              "a = [2, 5, 9]; b = [3, 4, 10]\ni = j = 0; c = []\nwhile i < 3 and j < 3:\n    if a[i] <= b[j]:\n        c.append(a[i]); i += 1\n    else:\n        c.append(b[j]); j += 1\n    print(i, j, c[-1])"),
        trace("Căutare binară", "<p>Căutăm x = 16 în v = [1, 4, 7, 9, 16, 20, 25]. Completează st, dr, m după fiecare iterație.</p>",
              "v = [1, 4, 7, 9, 16, 20, 25]\nx = 16\nst, dr = 0, 6\nwhile st <= dr:\n    m = (st + dr) // 2\n    if v[m] == x:\n        break\n    if v[m] < x:\n        st = m + 1\n    else:\n        dr = m - 1", ["st", "dr", "m"],
              "v = [1, 4, 7, 9, 16, 20, 25]\nx = 16\nst, dr = 0, 6\nwhile st <= dr:\n    m = (st + dr) // 2\n    if v[m] == x:\n        print(st, dr, m)\n        break\n    if v[m] < x:\n        st = m + 1\n    else:\n        dr = m - 1\n    print(st, dr, m)"),
        puzzle("Pereche cu suma S", "<p>Lista sortată, valori distincte. Afișează prima pereche (a, b) cu a + b = S găsită cu doi indici, sau <code>-1</code>.</p>",
               "v = list(map(int, input().split()))\nS = int(input())\ni, j = 0, len(v) - 1\nrez = -1\nwhile i < j:\n    if v[i] + v[j] == S:\n        rez = (v[i], v[j])\n        break\n    elif v[i] + v[j] < S:\n        i += 1\n    else:\n        j -= 1\nprint(*rez if rez != -1 else [-1])", "1 3 4 6 9\n10\n", "1 9"),
        P("Intersecția a două liste sortate", "mediu", "Se dau două liste sortate crescător cu valori distincte, pe două linii. Afișează valorile comune, crescător, folosind doi indici, sau <code>-</code>.",
          "a = list(map(int, input().split()))\nb = list(map(int, input().split()))\ni = j = 0\nr = []\nwhile i < len(a) and j < len(b):\n    if a[i] == b[j]:\n        r.append(a[i]); i += 1; j += 1\n    elif a[i] < b[j]:\n        i += 1\n    else:\n        j += 1\nprint(*r if r else ['-'])", "1 3 5 7 9\n2 3 4 7 10", "1 2\n3 4", "5\n5"),
    ],
    quiz=[("În interclasare, după ce copiezi a[i], avansezi:", ["ambii indici", "doar i", "doar j", "niciunul"], 1, "Doar indicele listei din care ai luat."),
          ("Ce faci când una dintre liste se termină?", ["te oprești", "copiezi restul celeilalte", "o iei de la capăt", "sortezi"], 1, "Restul celeilalte este deja sortat."),
          ("Căutarea binară funcționează doar dacă lista este:", ["scurtă", "sortată", "fără numere negative", "de lungime pară"], 1, "Altfel înjumătățirea nu e corectă.")],
))

LECTII.append(dict(
    id="x10", nr="10", scurt="Tipar: subprogram (Subiectul II.1)", titlu="Tiparul 8: SUBPROGRAMUL – de la enunț la funcție (ca la Subiectul II.1)",
    programa="Programa cap. 5.A (*): subprograme; modelul oficial 2027, Subiectul al II-lea, 1",
    obiective=["citirea antetului din enunț: nume, parametri, ce se returnează și în ce ordine", "separarea: subprogramul face un lucru, programul îl folosește", "cum se punctează (antet, calcul, return, apeluri utile)"],
    teorie=ADHD + """
<p>La Subiectul II.1 primești <b>specificația</b> unui subprogram („are parametrii n și s…, returnează, în această ordine, …”) și o problemă în care trebuie să-l folosești. Baremul dă puncte separat pentru: antet corect (1 p), calculul din subprogram (3 p), <code>return</code> în ordinea cerută (1 p), citire, prelucrare, <b>apeluri utile</b> (1 p), afișare, sintaxă.</p>"""
    + C('''def numarare(n, s):              # 1) antet: EXACT numele și parametrii din enunț
    unu = minus = 0                # 2) calculul (aici: tiparul NUMĂRARE)
    for i in range(n):
        if s[i] == 1:
            unu += 1
        elif s[i] == -1:
            minus += 1
    return unu, minus              # 3) returnare, în ORDINEA cerută

# 4) programul: citește, apelează subprogramul unde ajută, prelucrează, afișează
m, n = map(int, input().split())
for _ in range(m):
    rand = list(map(int, input().split()))
    a, b = numarare(n, rand)       # apel util: îmi dă exact ce-mi trebuie
    print(n - a - b)               # locuri libere pe rând''', "șablon") + """
<p><b>Strategie:</b> scrie întâi subprogramul (puncte sigure), apoi programul. Chiar dacă nu termini partea grea, antetul + calculul + return + citirea + un apel util + afișarea aduc deja jumătate din punctaj.</p>""",
    exercitii=[
        puzzle("Subprogramul și programul", "<p>Subprogramul <code>cifre(n)</code> returnează, în această ordine, numărul de cifre pare și numărul de cifre impare ale lui n (n &gt; 0). Programul citește un număr și afișează rezultatele.</p>",
               "def cifre(n):\n    p = i = 0\n    while n > 0:\n        if n % 10 % 2 == 0:\n            p += 1\n        else:\n            i += 1\n        n //= 10\n    return p, i\n\n\nx = int(input())\na, b = cifre(x)\nprint(a, b)", "2025\n", "3 1"),
        P("Subprogramul divizori", "mediu", "Subprogramul <code>divizori(n)</code> returnează numărul de divizori ai lui n (n ≥ 1). Scrie subprogramul și un program care citește m numere (pe prima linie m, pe a doua numerele) și afișează numerele care au exact 3 divizori, separate prin spațiu, sau <code>nu exista</code>.",
          "def divizori(n):\n    k = 0\n    d = 1\n    while d * d <= n:\n        if n % d == 0:\n            k += 1 if d * d == n else 2\n        d += 1\n    return k\n\n\nm = int(input())\nv = list(map(int, input().split()))\nrez = [x for x in v if divizori(x) == 3]\nprint(*rez if rez else ['nu exista'])",
          "6\n4 9 10 25 7 49", "3\n2 3 6", "1\n1"),
        P("Ca la examen: numărare + reorganizare", "dificil", "Subprogramul <code>numarare(n, s)</code> returnează, în această ordine, câte valori din lista s (n elemente din [-1, 1]) sunt egale cu 1 și câte cu -1. Programul citește n și lista, apoi afișează lista reorganizată: întâi toate valorile -1, apoi toate 0, apoi toate 1 (fără sort), folosind subprogramul.",
          "def numarare(n, s):\n    a = b = 0\n    for i in range(n):\n        if s[i] == 1:\n            a += 1\n        elif s[i] == -1:\n            b += 1\n    return a, b\n\n\nn = int(input())\ns = list(map(int, input().split()))\na, b = numarare(n, s)\nrez = [-1] * b + [0] * (n - a - b) + [1] * a\nprint(*rez)",
          "9\n1 1 -1 0 -1 0 0 1 0", "1\n0", "3\n1 1 1"),
    ],
    quiz=[("Enunțul spune „returnează, în această ordine, minimul și maximul”. Care return este corect?", ["return mx, mn", "return mn, mx", "print(mn, mx)", "return [mx]"], 1, "Ordinea contează la barem."),
          ("Ce înseamnă „apeluri utile ale subprogramului”?", ["un apel oarecare, oriunde", "apeluri al căror rezultat este folosit în rezolvare", "apeluri recursive", "cel puțin 10 apeluri"], 1, "Rezultatul trebuie folosit."),
          ("Ce scrii întâi la Subiectul II.1?", ["programul principal", "subprogramul (puncte sigure)", "comentariile", "nimic"], 1, "Antet + calcul + return = puncte sigure.")],
))

LECTII.append(dict(
    id="x11", nr="11", scurt="Tipar: fișier + eficiență (II.2)", titlu="Tiparul 9: FIȘIER + ALGORITM EFICIENT + JUSTIFICARE (ca la Subiectul II.2)",
    programa="Programa cap. 5.A (*): fișiere text; cap. 2: eficiența algoritmilor; modelul oficial 2027, Subiectul al II-lea, 2",
    obiective=["cum citești dintr-un fișier, inclusiv doar câteva caractere", "ideea „nu construi tot, calculează doar ce trebuie” (ca la șirul de „cuvinte” din model)", "un șablon de descriere a metodei și de justificare a eficienței"],
    teorie=ADHD + """
<p>La II.2 baremul dă 4 puncte doar pe text: <b>descrierea metodei (2 p)</b> și <b>justificarea eficienței (2 p)</b>, plus 2 p dacă algoritmul este liniar și economic la memorie. Le poți lua chiar dacă programul nu e perfect.</p>
<h3>Șablon de descriere (completează golurile)</h3>
<p>„Citesc datele o singură dată, [cum: număr cu număr / linie cu linie]. Pentru fiecare valoare [ce fac: actualizez un vector de frecvență / compar cu valoarea anterioară / …]. La final [ce determin]. <b>Eficiență:</b> fiecare valoare este prelucrată o singură dată, deci timpul este liniar în numărul de valori; memoria folosită este [constantă / cât numărul de valori posibile], pentru că nu păstrez [toate numerele / termenii șirului], ci doar [ce păstrez].”</p>
<h3>Ideea din modelul oficial: calculează doar lungimile</h3>"""
    + C('''f = open("titu2027.in")
x = f.readline().strip()
n = int(f.readline())
a, b = len(x), len(x) + 1     # lungimile lui s1 și s2 – NU construim cuvintele
while b != n:
    a, b = b, a + b           # ca la Fibonacci
print(f.read(a))              # termenul anterior = primele a caractere ale celui dat
f.close()''', "python") + """
<p><b>Semne de „eficient”:</b> date mari (10<sup>6</sup>), valori dintr-un interval mic (→ vector de frecvență), date ordonate (→ doi indici / căutare binară), un șir definit recursiv (→ calculezi doar ce trebuie, nu tot).</p>""",
    exercitii=[
        puzzle("Citirea din fișier", "<p>Fișierul <code>numere.in</code> conține numere naturale; afișează câte sunt pare. Ordonează liniile.</p>",
               "f = open('numere.in')\nk = 0\nfor linie in f:\n    for t in linie.split():\n        if int(t) % 2 == 0:\n            k += 1\nf.close()\nprint(k)"),
        P("Termenul anterior (modelul 2027)", "dificil", "Exact cerința din modelul oficial: fișierul <code>titu2027.in</code> conține x (una sau două litere mari), n (n ≥ 4) și un termen de n caractere al șirului s<sub>1</sub> = x, s<sub>2</sub> = x*, s<sub>k</sub> = s<sub>k−1</sub>s<sub>k−2</sub>. Afișează termenul care îl precede.",
          "f = open('titu2027.in')\nx = f.readline().strip()\nn = int(f.readline())\na, b = len(x), len(x) + 1\nwhile b != n:\n    a, b = b, a + b\nprint(f.read(a))\nf.close()",
          fis=[{"titu2027.in": "DA\n13\nDA*DADA*DA*DA\n"}, {"titu2027.in": "B\n5\nB*BB*\n"}, {"titu2027.in": "XY\n8\nXY*XYXY*\n"}]),
        P("Numerele de două cifre lipsă", "mediu", "Fișierul <code>bac.txt</code> conține numere naturale din [0, 100]. Afișează, crescător, numerele de exact două cifre care nu apar în fișier (vector de frecvență, o singură parcurgere).",
          "ap = [0] * 101\nwith open('bac.txt') as f:\n    for linie in f:\n        for t in linie.split():\n            ap[int(t)] = 1\nprint(*[x for x in range(10, 100) if not ap[x]])",
          fis=[{"bac.txt": " ".join(str(x) for x in range(0, 101) if x % 9) + "\n"}, {"bac.txt": " ".join(str(x) for x in range(10, 100) if x != 50) + "\n"}]),
        dict(tip="aplicatie", titlu="Scrie descrierea și justificarea", nivel="tip subiect", enunt="<p>Pentru problema „Numerele de două cifre lipsă” de mai sus, scrie descrierea metodei și justificarea eficienței, folosind șablonul din teorie (4–6 rânduri).</p>",
             model="<p>„Folosesc un vector <code>ap</code> cu 101 componente, inițial nule, indexat după valoare. Citesc numerele din fișier o singură dată și, pentru fiecare număr x, marchez <code>ap[x] = 1</code>. La final parcurg valorile de la 10 la 99 și le afișez pe cele nemarcate. <b>Eficiență:</b> fiecare număr din fișier este prelucrat o singură dată, deci timpul este liniar în numărul de valori; memoria este constantă (101 componente), independentă de numărul de valori, pentru că nu păstrez numerele citite, ci doar dacă au apărut.”</p>",
             criterii=["am descris structura folosită (vectorul de apariții) și cum se actualizează", "am spus că datele se parcurg o singură dată", "am justificat timpul (liniar)", "am justificat memoria (constantă / nu păstrez numerele)"]),
    ],
    quiz=[("Cât valorează, în baremul modelului, descrierea metodei + justificarea eficienței la II.2?", ["1 p", "2 p", "4 p", "6 p"], 2, "2 p + 2 p."),
          ("Numere dintr-un interval mic, citite dintr-un fișier mare – ce structură folosești?", ["o listă cu toate numerele, apoi sort", "un vector de frecvență", "un dicționar de liste", "recursivitate"], 1, "Timp liniar, memorie constantă."),
          ("Ce citește <code>f.read(5)</code>?", ["5 linii", "următoarele 5 caractere", "al cincilea număr", "tot fișierul"], 1, "Exact 5 caractere de la poziția curentă.")],
))

LECTII.append(dict(
    id="x12", nr="12", scurt="Recursivitate pas cu pas", titlu="Recursivitatea urmărită pas cu pas: stiva de apeluri",
    programa="Programa cap. 5.A (*): subprograme recursive; cap. 4: Divide et impera, Backtracking",
    obiective=["ce se întâmplă la fiecare apel (o „fișă” nouă pe stivă)", "ordinea: coborâre (apeluri) și urcare (revenire)", "urmărirea unui backtracking ca la Subiectul I.1"],
    teorie=ADHD + """
<p>Imaginează fiecare apel ca pe un post-it lipit peste cel vechi: are propriile valori ale parametrilor. Când apelul se termină, post-it-ul se dezlipește și continui pe cel de dedesubt, <em>exact de unde ai rămas</em>.</p>"""
    + CO('''def f(n):
    print("intru", n)
    if n == 0:
        return 0
    r = n % 10 + f(n // 10)
    print("ies", n, "->", r)
    return r

f(352)''') + """
<p><b>Regulă practică:</b> desenează apelurile unul sub altul (coborâre), apoi completează rezultatele de jos în sus (urcare).</p>""",
    exercitii=[
        trace("Stiva de apeluri", "<p>Pentru <code>f(352)</code> de mai sus, completează, în ordinea în care se termină apelurile, valoarea lui n și ce returnează apelul.</p>",
              "def f(n):\n    if n == 0:\n        return 0\n    return n % 10 + f(n // 10)\n\nf(352)", ["n", "returnează"],
              "def f(n):\n    if n == 0:\n        print(n, 0)\n        return 0\n    r = n % 10 + f(n // 10)\n    print(n, r)\n    return r\n\nf(352)"),
        trace("Backtracking: combinări de 4 luate câte 2", "<p>Completează, în ordine, primele soluții generate (x1 și x2).</p>",
              "x = []\ndef bt(start):\n    if len(x) == 2:\n        print(*x); return\n    for v in range(start, 5):\n        x.append(v); bt(v + 1); x.pop()\nbt(1)", ["x1", "x2"],
              "x = []\ndef bt(start):\n    if len(x) == 2:\n        print(*x); return\n    for v in range(start, 5):\n        x.append(v); bt(v + 1); x.pop()\nbt(1)"),
        puzzle("Suma recursivă a cifrelor pare", "<p>Funcția recursivă returnează suma cifrelor pare ale lui n.</p>",
               "def sp(n):\n    if n == 0:\n        return 0\n    c = n % 10\n    if c % 2 == 0:\n        return c + sp(n // 10)\n    return sp(n // 10)\n\n\nprint(sp(int(input())))", "28374\n", "14"),
        P("Recursiv: cifra maximă", "mediu", "Scrie o funcție <strong>recursivă</strong> <code>cmax(n)</code> care returnează cifra maximă a lui n (n ≥ 0) și un program care o folosește pentru numărul citit.",
          "def cmax(n):\n    if n < 10:\n        return n\n    return max(n % 10, cmax(n // 10))\n\n\nprint(cmax(int(input())))", "39193", "0", "7", "102"),
    ],
    quiz=[("Ce valori are n în apelurile succesive pentru f(352)?", ["352, 35, 3, 0", "352, 52, 2, 0", "3, 5, 2", "352, 35, 3"], 0, "Se taie câte o cifră, până la cazul de bază 0."),
          ("Ce se execută după ce un apel recursiv se termină?", ["programul se oprește", "instrucțiunile de după apel, în apelul anterior", "se reia de la început", "nimic"], 1, "Revenirea continuă exact de unde a rămas."),
          ("La backtracking pentru combinări, de ce apelăm bt(v + 1)?", ["ca să sară peste soluții", "ca următorul element să fie mai mare (fără repetări)", "ca să crească viteza", "din obișnuință"], 1, "Condiția x1 < x2 < … garantează că fiecare combinare apare o singură dată.")],
))
