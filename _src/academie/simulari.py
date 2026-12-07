"""Simulări de probă scrisă pe structura modelului oficial 2027 (MEC – CNCE, 14 iulie 2027):
Subiectul I: prezentarea unui algoritm (15 p) + prezentarea unei teme de sisteme de calcul/TIC (15 p);
Subiectul al II-lea: program cu subprogram (15 p) + program cu fișier și eficiență (15 p);
Subiectul al III-lea: metodică pe extrase din programe/standarde (2 × 15 p). Total 90 p + 10 din oficiu.
build.py rulează toate programele-model ('cod_model') pe datele din enunț și verifică 'asteptat'."""
from util import C, T

LECTII = []


def D(enunt, p, barem, model, **kw):
    d = dict(tip="deschis", enunt=enunt, p=p, barem=barem, model=model)
    d.update(kw)
    return d


def tabel(cap, *randuri):
    return T(cap, *randuri)


REGULI = ("<p class='hint'>Toate subiectele sunt obligatorii. Se acordă zece puncte din oficiu. Timpul de lucru efectiv este de patru ore. "
          "Programele și subprogramele cerute se implementează în Python; modulele utilizate pot fi exclusiv <code>builtins</code>, <code>io</code>, <code>math</code> "
          "și cele precizate explicit în enunț. Identificatorii trebuie să corespundă semnificației asociate.</p>")

# barem-tip pentru prezentarea unui algoritm (după modelul oficial)
BAREM_ALG = [("descriere coerentă a etapelor algoritmului (modul de extindere/modificare a unei soluții parțiale și mecanismul de trecere la soluția următoare; parțial: câte 1 p)", 3),
             ("exemplificare a etapelor pe datele cerute (aplicarea extinderii și a trecerii la soluția următoare; parțial: câte 1 p)", 3),
             ("apreciere a complexității (durata de executare)", 1),
             ("enunțul unei probleme adecvate", 1),
             ("descriere coerentă a soluției problemei enunțate", 2),
             ("implementare Python a soluției (algoritm care parcurge pașii, dar cu detalii care conduc la rezolvare parțială: 3 p)", 5)]

BAREM_ITEMI = lambda tip: [(f"precizarea categoriei din care fac parte itemii {tip}", 1),
                           ("patru caracteristici/cerințe de proiectare (4 × 2 p)", 8),
                           ("enunțurile celor doi itemi, pe conținuturile secvențelor A și B (2 × 2 p)", 4),
                           ("răspunsurile așteptate / descrierea etapelor de obținere (2 × 1 p)", 2)]

BAREM_STRAT = [("precizarea formei de organizare", 1), ("justificarea alegerii formei de organizare, din perspectiva competenței", 1),
               ("mijloc de învățământ adecvat", 1), ("metodă didactică adecvată", 1), ("activitate de învățare adecvată", 1),
               ("detalierea activității profesorului", 2), ("detalierea activității elevilor", 2),
               ("două sarcini de lucru, corecte științific și corelate cu nivelurile de performanță din standard (2 × 3 p; parțial: câte 1 p pentru corectitudine științifică și pentru corespondența cu standardul)", 6)]

SIMULARI = []

# =====================================================================================================
# MODELUL OFICIAL 2027
# =====================================================================================================
SECV_A = tabel(["Competențe specifice", "Conținuturi"],
               ["1.5. Transpunerea unei probleme din limbaj natural în limbaj de grafuri, folosind corect terminologia specifică<br>1.6. Descrierea unor algoritmi simpli de verificare a unor proprietăți specifice grafurilor",
                "Grafuri orientate și neorientate • Terminologie și proprietăți ([...] subgraf, graf parțial [...])"]) + \
    "<p class='hint'>(Programe școlare de INFORMATICĂ, clasa a XI-a, OMECI nr. 5099/2009)</p>"
SECV_B = ("<p><b>Competență specifică</b> CS.1.1. Utilizarea eficientă a instrumentelor specializate în scopul realizării unei prezentări</p>" +
          tabel(["Domeniu", "Conținuturi"], ["Prezentări", "Operații de editare a unei prezentări: inserare, copiere, mutare, ștergere a unui diapozitiv/obiect"]) +
          "<p class='hint'>(Programe școlare de INFORMATICĂ ȘI TIC, clasa a VI-a, OMEN nr. 3393/2017)</p>" +
          tabel(["Standard de învățare", "Nivel", "Descriptor"],
                ["Elevul utilizează funcții și instrumente ale unei aplicații dedicate prezentărilor digitale pentru a opera cu elemente de structură și conținut, prin editare, formatări, expunere și efecte de bază",
                 "De bază", "Elevul utilizează, cu sprijin, funcții și instrumente ale unei aplicații dedicate prezentărilor digitale pentru a opera cu elemente simple de structură și conținut (casete text, forme predefinite), prin editare, formatări, expunere, în pași ghidați, în contexte familiare"],
                ["", "Consolidat", "Elevul utilizează, independent, funcții și instrumente ale unei aplicații dedicate prezentărilor digitale pentru a opera cu mai multe elemente de structură și conținut prin editare, formatări de bază, expunere, în contexte familiare"]) +
          "<p class='hint'>(Standarde naționale de evaluare, INFORMATICĂ ȘI TIC, clasa a VI-a, OMEC nr. 4615/2026)</p>")

SIMULARI.append(dict(id="s0", titlu="Modelul oficial 2027 – rezolvat", tema="modelul publicat de MEC–CNCE pentru 14 iulie 2027: generarea combinărilor, dispozitive de intrare, subprogram + listă, șir de „cuvinte” din fișier, strategie didactică, itemi cu alegere duală",
    intro=REGULI + "<p class='hint'>Enunțurile și baremul sunt cele din modelul oficial (Tit_050_Informatica_P_2027). Rezolvările-model sunt ale noastre – baremul punctează orice rezolvare corectă. Anexa oficială cu semnăturile funcțiilor permise (builtins, io, math) se primește la examen.</p>",
    subiecte=[
    dict(titlu="Subiectul I", punctaj=30, itemi=[
        D("<p><b>1.</b> Prezentați un algoritm de generare a tuturor combinărilor unei mulțimi, având în vedere:</p><ul><li>descriere în limbaj natural și exemplificare a etapelor algoritmului ales, pentru determinarea primelor 5 combinări de câte 3 elemente ale unei mulțimi de 5 numere;</li><li>apreciere a complexității algoritmului ales, din punctul de vedere al duratei de executare;</li><li>un exemplu de utilizare a algoritmului ales în rezolvarea unei probleme (precizare a enunțului, descriere a unei soluții în limbaj natural, implementare a soluției în Python).</li></ul>",
          15, BAREM_ALG,
          """<p><b>Algoritmul ales: backtracking.</b> Combinările de n elemente luate câte k se generează ca șiruri strict crescătoare x[1] &lt; x[2] &lt; … &lt; x[k] de valori din {1, …, n} (fiecare combinare apare o singură dată, în ordine lexicografică).</p>
<p><b>Descriere.</b> Soluția se construiește poziție cu poziție, ca într-o stivă. <em>Extinderea soluției parțiale</em>: pe poziția curentă p se pune cea mai mică valoare nefolosită care respectă condiția de continuare x[p] &gt; x[p−1] (pentru p = 1, valoarea 1); dacă p = k, s-a obținut o soluție, care se afișează. <em>Trecerea la soluția următoare</em>: valoarea de pe poziția curentă se mărește cu 1; dacă depășește limita (n − k + p, altfel nu mai încap valorile următoare), se revine la poziția anterioară (pasul „înapoi”) și se mărește valoarea de acolo. Algoritmul se oprește când prima poziție își epuizează valorile.</p>
<p><b>Exemplificare</b> pentru mulțimea {1, 2, 3, 4, 5} și k = 3:</p><ol>
<li>x = (1) → (1, 2) → (1, 2, 3): poziția 3 este ultima ⇒ <b>soluția 1: 1 2 3</b>;</li>
<li>pe poziția 3 se trece la valoarea următoare: (1, 2, 4) ⇒ <b>soluția 2</b>; apoi (1, 2, 5) ⇒ <b>soluția 3</b>;</li>
<li>pe poziția 3 nu mai există valori (5 este maximul) ⇒ revenire la poziția 2: 2 → 3, apoi extindere cu cea mai mică valoare &gt; 3: (1, 3, 4) ⇒ <b>soluția 4</b>;</li>
<li>pe poziția 3: 4 → 5: (1, 3, 5) ⇒ <b>soluția 5</b>.</li></ol>
<p><b>Complexitate.</b> Se generează C(n, k) soluții, iar fiecare se construiește/afișează în O(k) ⇒ timp O(k · C(n, k)); în cel mai rău caz (k ≈ n/2) numărul de soluții crește exponențial cu n.</p>
<p><b>Aplicație. Enunț:</b> Se citesc n, k, S și punctajele a n elevi. Afișați câte echipe de k elevi au punctajul total cel puțin S. <b>Soluție:</b> generăm, cu backtracking, toate combinările de k indici; pentru fiecare calculăm suma punctajelor și o numărăm dacă este ≥ S. Pentru a nu recalcula sume, transmitem suma parțială ca parametru.</p>""",
          cod_model="""def bt(p, start, suma):
    global cnt
    if p == k:
        if suma >= S:
            cnt += 1
        return
    for i in range(start, n):
        bt(p + 1, i + 1, suma + a[i])


n, k, S = map(int, input().split())
a = list(map(int, input().split()))
cnt = 0
bt(0, 0, 0)
print(cnt)""", intrare="5 3 20\n9 4 7 8 2", asteptat="3"),
        D("<p><b>2.</b> Prezentați dispozitivele de intrare în cadrul unui sistem de calcul, precizând:</p><ul><li>funcția de bază îndeplinită în cadrul sistemului de calcul;</li><li>trei exemple de tipuri de dispozitive de intrare (denumire, un parametru care exprimă performanța în îndeplinirea funcției de bază, un exemplu de valoare a acestui parametru, cu unitatea de măsură corespunzătoare, după caz);</li><li>un tip de program și un tip de dispozitiv hardware asociate dispozitivelor de intrare pentru comunicarea acestora cu sistemul de calcul;</li><li>două modalități prin care se realizează interacțiunea dintre dispozitivele de intrare și procesor, din punctul de vedere al îndeplinirii funcției lor de bază.</li></ul>",
          15, [("funcția de bază (direcția de transmitere a datelor: din exterior spre sistemul de calcul)", 2), ("denumirile a trei tipuri de dispozitive (3 × 1 p)", 3),
               ("parametrii care exprimă performanța (3 × 1 p)", 3), ("exemple de valori, cu unități de măsură (3 × 1 p)", 3),
               ("tip de program asociat (de exemplu driver)", 1), ("tip de dispozitiv hardware asociat (de exemplu controler, interfață/port)", 1),
               ("două modalități de interacțiune cu procesorul (de exemplu interogare periodică, întreruperi) (2 × 1 p)", 2)],
          """<p><b>Funcția de bază:</b> dispozitivele de intrare preiau date și comenzi din exterior (de la utilizator sau din mediu) și le transformă în semnale/date binare transmise spre sistemul de calcul (unitatea centrală și memorie); fluxul de date este dinspre exterior spre calculator.</p>"""
          + tabel(["Dispozitiv", "Parametru de performanță", "Exemplu de valoare"],
                  ["mouse", "rezoluția senzorului", "1600 DPI"], ["tastatură", "timpul de răspuns (sau rata de interogare)", "1 ms (1000 Hz)"],
                  ["scanner", "rezoluția optică de scanare", "600 × 600 DPI"], ["(alternativ) cameră web", "rezoluția video / cadre pe secundă", "1920 × 1080 px, 30 fps"]) +
          """<p><b>Program asociat:</b> <em>driverul</em> dispozitivului – programul prin care sistemul de operare comunică cu dispozitivul. <b>Dispozitiv hardware asociat:</b> <em>controlerul</em> de dispozitiv / interfața (de exemplu controlerul USB și portul USB).</p>
<p><b>Modalități de interacțiune cu procesorul:</b> 1) <em>interogarea periodică</em> (polling) – procesorul verifică la intervale regulate starea dispozitivului; 2) <em>întreruperile</em> – dispozitivul semnalează procesorului printr-o cerere de întrerupere că are date (de exemplu la apăsarea unei taste), iar procesorul execută rutina de tratare. (Se poate menționa și transferul DMA pentru volume mari de date.)</p>"""),
    ]),
    dict(titlu="Subiectul al II-lea", punctaj=30, itemi=[
        D("""<p><b>1.</b> Subprogramul <code>numarare</code> are doi parametri: <b>n</b>, prin care primește un număr natural; <b>s</b>, prin care accesează o listă cu n elemente, numere întregi din intervalul [-1, 1]. Subprogramul returnează, în această ordine, numărul de valori din listă egale cu 1, respectiv cu -1.</p><p>Exemplu: pentru n = 9 și lista (1, 1, -1, 0, -1, 0, 0, 1, 0), subprogramul returnează numerele 3 și 2.</p>
<p>La un concurs de dezbateri, participanții au primit câte un bilet, pe care este înscris numărul 1, dacă fac parte din echipa care susține tema dezbătută, sau -1, dacă fac parte din echipa adversă. Locurile din sală sunt organizate pe rânduri și, inițial, participanții sunt plasați aleator, astfel încât cel mult jumătate din locurile oricărui rând să fie ocupate de participanți din aceeași echipă. Organizatorii au decis repoziționarea participanților de pe fiecare rând, astfel încât locul de la mijlocul acestuia să fie lăsat liber și să se ocupe locuri începând de lângă el spre stânga, de către cei cu -1 pe bilet, respectiv spre dreapta, de către cei cu 1 pe bilet, fără locuri libere între cei din aceeași echipă.</p>
<p>Scrieți un program Python care citește de la tastatură două numere naturale, m și n, cu n impar (numărul de rânduri, respectiv de locuri de pe rând), apoi, de pe următoarele m linii, câte n numere întregi din [-1, 1] (configurația inițială a fiecărui rând; locurile libere sunt notate cu 0). Programul determină rândul cu cele mai puține locuri libere și obține în memorie, într-o listă, configurația acestuia după aplicarea deciziilor de organizare, apoi afișează elementele listei, separate prin câte un spațiu. Dacă mai multe rânduri au același număr minim de locuri libere, se alege primul. Programul cuprinde definiția completă a subprogramului precizat și apeluri utile ale acestuia.</p>
<p>Exemplu: pentru m = 5, n = 7 și rândurile <code>0 1 0 -1 0 0 0</code> / <code>-1 1 1 0 0 -1 1</code> / <code>1 -1 -1 -1 0 1 0</code> / <code>0 0 1 1 -1 0 -1</code> / <code>-1 1 -1 -1 0 0 1</code> se obține lista <code>0 -1 -1 0 1 1 1</code>.</p>""",
          15, [("antetul subprogramului (nume, parametri, delimitatori)", 1), ("determinarea în subprogram a celor două numere (parțial: câte 1 p)", 3), ("returnarea rezultatelor în ordinea cerută", 1),
               ("citirea datelor", 1), ("obținerea în memorie a listei (parțial: câte 1 p pentru minim, valoarea nulă la mijloc, secvența de nenule consecutive, secvența de nule consecutive)", 6),
               ("apeluri utile ale subprogramului", 1), ("afișarea datelor", 1), ("corectitudine sintactică globală", 1)],
          """<p><b>Idee:</b> numărul de locuri libere ale unui rând este n − (nr. de 1) − (nr. de -1), deci subprogramul ne dă direct ce ne trebuie. Pentru rândul ales construim o listă de n zerouri, mijlocul fiind poziția n // 2; punem câte -1 pe pozițiile mij−1, mij−2, … și câte 1 pe pozițiile mij+1, mij+2, … (condiția din enunț garantează că încap). Comparația strictă (&lt;) păstrează primul rând la egalitate.</p>""",
          cod_model="""def numarare(n, s):
    unu = minus = 0
    for i in range(n):
        if s[i] == 1:
            unu += 1
        elif s[i] == -1:
            minus += 1
    return unu, minus


m, n = map(int, input().split())
best = None
liber_min = n + 1
for _ in range(m):
    rand = list(map(int, input().split()))
    a, b = numarare(n, rand)
    liber = n - a - b
    if liber < liber_min:
        liber_min = liber
        best = (a, b)
a, b = best
mij = n // 2
rez = [0] * n
for i in range(1, b + 1):
    rez[mij - i] = -1
for i in range(1, a + 1):
    rez[mij + i] = 1
print(*rez)""", intrare="5 7\n0 1 0 -1 0 0 0\n-1 1 1 0 0 -1 1\n1 -1 -1 -1 0 1 0\n0 0 1 1 -1 0 -1\n-1 1 -1 -1 0 0 1", asteptat="0 -1 -1 0 1 1 1"),
        D("""<p><b>2.</b> Pornind de la un „cuvânt” dat, x, se obține un șir s de „cuvinte” după regula: s<sub>1</sub> = x, s<sub>2</sub> = xy, s<sub>n</sub> = s<sub>n−1</sub>s<sub>n−2</sub> dacă n &gt; 2, unde y este „cuvântul” format doar din caracterul <code>*</code>, iar ab este concatenarea „cuvintelor” a și b.</p><p>Exemplu: dacă x este DA, șirul este DA, DA*, DA*DA, DA*DADA*, DA*DADA*DA*DA, …</p>
<p>Fișierul text <code>titu2027.in</code> conține pe prima linie „cuvântul” x (una sau două litere mari), pe a doua linie un număr natural n (n ≥ 4), iar pe a treia linie un șir de n caractere, reprezentând un termen al șirului s. Se cere să se afișeze pe ecran termenul care îl precede în șir pe cel dat în fișier. Proiectați un algoritm eficient din punctul de vedere al timpului de executare și al memoriei utilizate.</p>
<p>Exemplu: pentru fișierul <code>DA</code> / <code>13</code> / <code>DA*DADA*DA*DA</code> se afișează <code>DA*DADA*</code>.</p><p>Scrieți programul Python corespunzător cerinței și descrieți în limbaj natural metoda de rezolvare, justificând eficiența acesteia.</p>""",
          15, [("operații cu fișiere (pregătire în vederea citirii, citirea datelor)", 1), ("determinarea termenului cerut (parțial: câte 2 p pentru calculul unui termen/lungimi din cele două anterioare și pentru actualizarea lor)", 6),
               ("algoritm eficient (liniar, memorie eficientă)", 2), ("afișarea datelor", 1), ("corectitudine sintactică globală", 1),
               ("descriere coerentă a metodei", 2), ("justificarea eficienței", 2)],
          """<p><b>Metoda:</b> deoarece s<sub>n</sub> = s<sub>n−1</sub>s<sub>n−2</sub>, termenul care precede un termen dat este exact <em>prefixul</em> lui, de lungime egală cu lungimea termenului anterior. Nu trebuie construite „cuvintele”: generăm doar șirul lungimilor – lg<sub>1</sub> = numărul de litere ale lui x (1 sau 2), lg<sub>2</sub> = lg<sub>1</sub> + 1, lg<sub>i</sub> = lg<sub>i−1</sub> + lg<sub>i−2</sub> – până obținem valoarea n citită; lungimea k generată imediat înainte este lungimea termenului cerut, iar rezultatul îl formează primele k caractere de pe a treia linie a fișierului.</p>
<p><b>Eficiență:</b> lungimile cresc ca șirul lui Fibonacci (exponențial), deci se generează doar O(log n) lungimi, cu memorie constantă (două variabile); citirea și afișarea celor k caractere este liniară în lungimea termenului, fără a construi alte șiruri. Algoritmul este liniar în timp și folosește memorie proporțională doar cu rezultatul afișat.</p>""",
          cod_model="""f = open("titu2027.in")
x = f.readline().strip()
n = int(f.readline())
a, b = len(x), len(x) + 1        # lungimile lui s1 și s2
while b != n:                    # generăm doar lungimile, până la n
    a, b = b, a + b
print(f.read(a))                 # primele a caractere ale termenului dat
f.close()""", fisiere={"titu2027.in": "DA\n13\nDA*DADA*DA*DA\n"}, asteptat="DA*DADA*"),
    ]),
    dict(titlu="Subiectul al III-lea", punctaj=30, intro="<p>Secvențele următoare, notate cu A și B, cuprind extrase din programele școlare și standardele naționale de evaluare pentru disciplinele informatică și informatică și TIC.</p><p><b>A:</b></p>" + SECV_A + "<p><b>B:</b></p>" + SECV_B, itemi=[
        D("<p><b>1.</b> Pentru secvența B, prezentați aspecte ale strategiei didactice utilizate în procesul de predare-învățare corespunzător, ținând cont de standardul național de evaluare, având în vedere:</p><ul><li>precizarea unei forme de organizare a activității didactice, justificând alegerea acesteia din perspectiva formării/dezvoltării competențelor specifice indicate în secvență;</li><li>exemplificarea modului în care forma de organizare aleasă favorizează formarea/dezvoltarea competenței specifice indicate, precizând unele elemente ale proiectării didactice: un mijloc de învățământ utilizat, o metodă didactică, o activitate de învățare și scenariul didactic pentru aceasta, detaliind activitatea profesorului și activitatea elevilor și menționând două sarcini de lucru, formulate având în vedere elementele de progres aferente nivelului de performanță.</li></ul>",
          15, BAREM_STRAT,
          """<p><b>Forma de organizare:</b> activitatea <em>individuală</em> la calculator (fiecare elev cu stația lui). <b>Justificare:</b> CS.1.1 vizează <em>utilizarea eficientă</em> a instrumentelor unei aplicații de prezentări – o deprindere practică care se formează doar prin exersare proprie; lucrul individual permite fiecărui elev să parcurgă operațiile de editare în ritmul său și profesorului să ofere sprijin diferențiat, în acord cu nivelurile „cu sprijin” (De bază) și „independent” (Consolidat) din standard.</p>
<p><b>Mijloc de învățământ:</b> calculatoare cu o aplicație de prezentări (de exemplu LibreOffice Impress/PowerPoint) și videoproiector; o prezentare-suport de 4 diapozitive, pregătită de profesor. <b>Metodă:</b> exercițiul (precedat de o scurtă demonstrație). <b>Activitate de învățare:</b> reorganizarea unei prezentări date despre „Anotimpuri” prin inserarea, copierea, mutarea și ștergerea de diapozitive și obiecte.</p>
<p><b>Scenariu.</b> <em>Profesorul</em> demonstrează la videoproiector, în 5 minute, operațiile (inserare diapozitiv nou, Copiere/Lipire, mutare prin tragere în vizualizarea Sortare diapozitive, ștergere), distribuie fișierul-suport și fișa cu sarcini, monitorizează lucrul, oferă indicii elevilor care au nevoie de sprijin (pași ghidați pe fișă) și verifică produsele. <em>Elevii</em> deschid fișierul, execută sarcinile în ordine, își salvează lucrarea cu numele lor, compară rezultatul cu imaginea-model din fișă și prezintă unui coleg ce operații au folosit.</p>
<p><b>Sarcina 1 (nivel De bază – cu sprijin, pași ghidați, elemente simple):</b> „Urmând pașii din fișă, inserați după diapozitivul 1 un diapozitiv nou și adăugați în el o casetă text cu titlul «Primăvara»; apoi ștergeți forma predefinită de pe diapozitivul 3.” <b>Sarcina 2 (nivel Consolidat – independent, mai multe elemente de structură și conținut):</b> „Fără a folosi fișa cu pași, copiați diapozitivul «Vara», mutați copia la finalul prezentării, înlocuiți textul și imaginea cu cele pentru «Iarna» și ordonați diapozitivele în ordinea anotimpurilor.”</p>"""),
        D("<p><b>2.</b> Prezentați itemii cu alegere duală, având în vedere:</p><ul><li>precizarea categoriei din care fac parte, din punctul de vedere al obiectivității evaluării;</li><li>precizarea a patru caracteristici/cerințe de proiectare a acestor itemi;</li><li>pentru fiecare dintre secvențele A și B, elaborarea a câte unui astfel de item, în vederea evaluării competențelor specifice indicate, utilizând conținuturile corespunzătoare; pentru fiecare item precizați enunțul și răspunsul așteptat, dacă acesta poate fi redactat pe foaia de examen, sau descrierea etapelor pentru obținerea acestuia, în caz contrar.</li></ul>",
          15, BAREM_ITEMI("cu alegere duală"),
          """<p><b>Categorie:</b> itemi <em>obiectivi</em> (corectarea nu depinde de evaluator; răspunsul este unul dintre cele două variante: adevărat/fals, da/nu, corect/greșit).</p>
<p><b>Caracteristici / cerințe de proiectare:</b> 1) fiecare enunț conține o singură idee, formulată clar, fără ambiguități; 2) se evită negațiile (mai ales cele duble) și termenii absoluți care sugerează răspunsul (întotdeauna, niciodată); 3) enunțurile adevărate și cele false au lungimi și complexitate asemănătoare, iar numărul lor este echilibrat în test; 4) permit testarea unui volum mare de elemente într-un timp scurt, dar, din cauza probabilității de 50% de ghicire, se folosesc în serii și în complementaritate cu alte tipuri de itemi; enunțurile vizează aspecte relevante, corelate cu competențele evaluate (nu detalii minore).</p>
<p><b>Item pentru A:</b> „Citiți cu atenție afirmația următoare. Dacă o considerați adevărată, încercuiți litera A; dacă o considerați falsă, încercuiți litera F. <em>Un graf parțial al unui graf neorientat are același număr de noduri ca graful din care a fost obținut.</em> A / F” – <b>răspuns așteptat:</b> A (graful parțial se obține eliminând doar muchii).</p>
<p><b>Item pentru B</b> (răspuns care nu poate fi redactat pe foaia de examen – se rezolvă la calculator): „În prezentarea primită, mutați diapozitivul 4 înaintea diapozitivului 2. Apoi stabiliți dacă afirmația este adevărată (A) sau falsă (F): <em>După mutare, diapozitivul care era pe poziția 2 ajunge pe poziția 3.</em>” – <b>etapele pentru obținerea răspunsului:</b> se deschide prezentarea, se trece în vizualizarea Sortare diapozitive, se trage diapozitivul 4 în fața diapozitivului 2, se observă noua ordine (1, 4, 2, 3) ⇒ răspuns: A.</p>"""),
    ]),
]))

# =====================================================================================================
# SIMULAREA 1 – structura modelului oficial
# =====================================================================================================
S1_A = tabel(["Competențe specifice (ilustrativ)", "Conținuturi"], ["1.2. Aplicarea algoritmilor de prelucrare a cifrelor unui număr natural", "Algoritmi elementari: cifrele unui număr, construirea unui număr din cifre"])
S1_B = (tabel(["Competență specifică (ilustrativ)", "Domeniu", "Conținuturi"], ["2.1. Utilizarea instrumentelor de editare și formatare a unui document text", "Editoare de text", "Formatarea caracterelor și a paragrafelor: font, dimensiune, stil, aliniere, spațiere"]) +
        tabel(["Nivel", "Descriptor (ilustrativ)"], ["De bază", "Elevul aplică, cu sprijin, formatări simple de caractere unui text dat, urmând pași ghidați"],
              ["Consolidat", "Elevul aplică independent formatări de caractere și de paragraf, adecvate scopului documentului"]))
SIMULARI.append(dict(id="s1", titlu="Simularea 1", tema="sortarea prin interclasare, memoria internă, subprogram minmax + temperaturi, frecvențe în fișier, strategie la editoare de text, itemi cu alegere multiplă",
    intro=REGULI, subiecte=[
    dict(titlu="Subiectul I", punctaj=30, itemi=[
        D("<p><b>1.</b> Prezentați algoritmul de sortare prin interclasare, având în vedere: descriere în limbaj natural și exemplificare a etapelor pentru lista (38, 27, 43, 3, 9, 82, 10); apreciere a complexității, din punctul de vedere al duratei de executare; un exemplu de utilizare în rezolvarea unei probleme (enunț, descriere a soluției, implementare în Python).</p>",
          15, BAREM_ALG,
          """<p><b>Descriere (Divide et impera):</b> dacă lista are cel mult un element, este deja sortată; altfel se <em>împarte</em> în două jumătăți, fiecare jumătate se <em>sortează</em> recursiv prin același procedeu, iar cele două liste sortate se <em>combină prin interclasare</em>: se compară repetat primele elemente rămase din fiecare listă și se copiază în rezultat cel mai mic; când una dintre liste se termină, se copiază restul celeilalte.</p>
<p><b>Exemplificare:</b> (38, 27, 43, 3, 9, 82, 10) → (38, 27, 43) și (3, 9, 82, 10) → … → perechile sortate (27, 38), (43), (3, 9), (10, 82) → interclasare: (27, 38, 43) și (3, 9, 10, 82) → interclasarea finală: 3 (din dreapta), 9, 10, 27, 38, 43, 82 ⇒ (3, 9, 10, 27, 38, 43, 82).</p>
<p><b>Complexitate:</b> lista se înjumătățește de aproximativ log₂ n ori, iar interclasările de pe fiecare nivel costă în total O(n) ⇒ O(n log n) în orice caz (memorie suplimentară O(n)).</p>
<p><b>Aplicație. Enunț:</b> se citesc n și n medii ale candidaților; afișați mediile în ordine descrescătoare. <b>Soluție:</b> sortăm prin interclasare, cu comparația inversată (se copiază întâi valoarea mai mare).</p>""",
          cod_model="""def interclasare(a, b):
    i = j = 0
    c = []
    while i < len(a) and j < len(b):
        if a[i] >= b[j]:
            c.append(a[i]); i += 1
        else:
            c.append(b[j]); j += 1
    return c + a[i:] + b[j:]


def sorteaza(v):
    if len(v) <= 1:
        return v
    m = len(v) // 2
    return interclasare(sorteaza(v[:m]), sorteaza(v[m:]))


n = int(input())
v = list(map(float, input().split()))
print(*sorteaza(v))""", intrare="5\n8.5 9.75 7 9.75 10", asteptat="10.0 9.75 9.75 8.5 7.0"),
        D("<p><b>2.</b> Prezentați memoria internă a unui sistem de calcul, precizând: funcția de bază; trei tipuri de memorie internă (denumire, un parametru care exprimă performanța, un exemplu de valoare cu unitatea de măsură); un tip de program și un tip de dispozitiv hardware asociate gestionării/accesului la memorie; două modalități prin care se realizează schimbul de date dintre memorie și procesor sau periferice.</p>",
          15, [("funcția de bază", 2), ("trei tipuri de memorie (3 × 1 p)", 3), ("parametri de performanță (3 × 1 p)", 3), ("exemple de valori cu unități (3 × 1 p)", 3),
               ("tip de program asociat", 1), ("tip de dispozitiv hardware asociat", 1), ("două modalități de schimb de date (2 × 1 p)", 2)],
          """<p><b>Funcția de bază:</b> memorează temporar programele aflate în execuție și datele cu care lucrează procesorul, permițând accesul rapid al acestuia la ele.</p>"""
          + tabel(["Tip", "Parametru", "Exemplu"], ["RAM (DDR5)", "capacitatea / frecvența efectivă", "16 GB / 5600 MT/s"], ["memoria cache (L3)", "capacitatea (sau latența)", "32 MB (câteva ns)"], ["ROM / flash cu firmware (UEFI)", "capacitatea", "32 MB"]) +
          "<p><b>Program asociat:</b> componenta de gestiune a memoriei a sistemului de operare (alocarea memoriei proceselor, memoria virtuală). <b>Dispozitiv hardware asociat:</b> controlerul de memorie (integrat în procesor) și magistralele de date/adrese.</p><p><b>Modalități de schimb de date:</b> 1) accesul procesorului prin magistrale (adresă + date + semnale de control), cu ierarhia cache → RAM; 2) DMA – transfer direct între periferice și memorie, fără implicarea procesorului pentru fiecare octet.</p>"),
    ]),
    dict(titlu="Subiectul al II-lea", punctaj=30, itemi=[
        D("""<p><b>1.</b> Subprogramul <code>minmax</code> are doi parametri: <b>n</b>, un număr natural, și <b>v</b>, o listă cu n numere întregi. Subprogramul returnează, în această ordine, cea mai mică și cea mai mare valoare din listă. Exemplu: pentru n = 5 și (3, -2, 8, 0, 8) returnează -2 și 8.</p>
<p>O stație meteo înregistrează, timp de m zile, câte n temperaturi pe zi. Scrieți un program Python care citește m și n, apoi m linii cu câte n numere întregi, determină ziua cu cea mai mică amplitudine termică (diferența dintre maxim și minim; la egalitate, prima zi) și obține în memorie o listă care conține temperaturile acelei zile, fiecare micșorată cu minimul zilei; afișează numărul zilei (de la 1) și elementele listei, separate prin spațiu. Programul conține definiția subprogramului și apeluri utile ale acestuia.</p>
<p>Exemplu: pentru m = 3, n = 4 și zilele <code>5 9 7 6</code> / <code>-2 1 0 -1</code> / <code>10 18 12 15</code> se afișează <code>2</code> și <code>0 3 2 1</code>.</p>""",
          15, [("antetul subprogramului", 1), ("determinarea minimului și maximului în subprogram", 3), ("returnarea rezultatelor în ordinea cerută", 1), ("citirea datelor", 1),
               ("determinarea zilei cu amplitudine minimă (primul la egalitate)", 3), ("obținerea în memorie a listei cerute", 3), ("apeluri utile ale subprogramului", 1), ("afișarea datelor", 1), ("corectitudine sintactică globală", 1)],
          "<p><b>Idee:</b> pentru fiecare zi apelăm <code>minmax</code>; păstrăm ziua cu amplitudinea strict mai mică (deci prima la egalitate) și lista ei; la final construim lista micșorată cu minimul.</p>",
          cod_model="""def minmax(n, v):
    mn = mx = v[0]
    for i in range(1, n):
        if v[i] < mn:
            mn = v[i]
        if v[i] > mx:
            mx = v[i]
    return mn, mx


m, n = map(int, input().split())
best_zi, best_amp, best_v = 0, None, None
for zi in range(1, m + 1):
    v = list(map(int, input().split()))
    mn, mx = minmax(n, v)
    if best_amp is None or mx - mn < best_amp:
        best_zi, best_amp, best_v = zi, mx - mn, v
mn, mx = minmax(n, best_v)
rez = [t - mn for t in best_v]
print(best_zi)
print(*rez)""", intrare="3 4\n5 9 7 6\n-2 1 0 -1\n10 18 12 15", asteptat="2\n0 3 2 1"),
        D("<p><b>2.</b> Fișierul <code>bac.in</code> conține cel mult 10<sup>6</sup> numere naturale din intervalul [10, 10<sup>9</sup>], separate prin spații. Se cere să se afișeze cel mai mare număr de exact două cifre care apare în fișier de cele mai multe ori; dacă în fișier nu există numere de două cifre, se afișează <code>nu exista</code>. Proiectați un algoritm eficient din punctul de vedere al timpului de executare și al memoriei. Scrieți programul Python și descrieți metoda, justificând eficiența.</p><p>Exemplu: pentru <code>12 300 45 12 99 45 7000 99</code> se afișează <code>99</code>.</p>",
          15, [("operații cu fișiere", 1), ("determinarea valorii cerute (parțial: câte 2 p pentru numărarea aparițiilor și pentru selectarea maximului la frecvență maximă)", 6),
               ("algoritm eficient (o parcurgere, vector de frecvență cu 100 de elemente)", 2), ("afișarea datelor / cazul „nu exista”", 1), ("corectitudine sintactică globală", 1), ("descrierea metodei", 2), ("justificarea eficienței", 2)],
          "<p><b>Metoda:</b> folosim un vector de frecvență f cu 100 de componente, inițial 0; parcurgem o singură dată numerele din fișier și, pentru fiecare număr x de două cifre (10 ≤ x ≤ 99), creștem f[x]. La final parcurgem valorile de la 99 descrescător până la 10 și reținem prima valoare cu frecvența maximă (astfel, la egalitate, rezultă cea mai mare). <b>Eficiență:</b> numerele se citesc o singură dată – timp liniar în numărul de valori; memoria folosită este constantă (100 de contoare), independentă de dimensiunea fișierului; nu se memorează numerele.</p>",
          cod_model="""f = [0] * 100
with open("bac.in") as fin:
    for linie in fin:
        for t in linie.split():
            x = int(t)
            if 10 <= x <= 99:
                f[x] += 1
rez, fmax = -1, 0
for x in range(99, 9, -1):
    if f[x] > fmax:
        rez, fmax = x, f[x]
print(rez if fmax > 0 else "nu exista")""", fisiere={"bac.in": "12 300 45 12 99 45 7000 99\n"}, asteptat="99"),
    ]),
    dict(titlu="Subiectul al III-lea", punctaj=30, intro="<p>Secvențele următoare sunt <b>ilustrative</b> (construite după modelul programelor și standardelor, pentru antrenament).</p><p><b>A</b> (Informatică, liceu):</p>" + S1_A + "<p><b>B</b> (Informatică și TIC, clasa a V-a):</p>" + S1_B, itemi=[
        D("<p><b>1.</b> Pentru secvența B, prezentați aspecte ale strategiei didactice, ținând cont de descriptorii de performanță: o formă de organizare, cu justificare; un mijloc de învățământ, o metodă didactică, o activitate de învățare și scenariul ei (activitatea profesorului și a elevilor) și două sarcini de lucru formulate având în vedere elementele de progres dintre niveluri.</p>",
          15, BAREM_STRAT,
          "<p><b>Forma:</b> activitate în perechi la calculator. <b>Justificare:</b> formatarea se învață prin practică; în perechi, elevii își verifică reciproc rezultatul și își explică instrumentele folosite, iar cei care au nevoie de sprijin (nivel De bază) îl primesc de la colegul de pereche și de la profesor. <b>Mijloc:</b> calculatoare cu editor de text, un document-suport („Invitație la serbare”) și fișa cu pași. <b>Metodă:</b> exercițiul, precedat de demonstrație. <b>Activitate:</b> transformarea unui text neformatat într-o invitație lizibilă.</p><p><b>Scenariu.</b> Profesorul demonstrează pe videoproiector schimbarea fontului, dimensiunii, stilului și alinierii, distribuie documentul, circulă printre perechi, pune întrebări („De ce ai centrat titlul?”) și validează produsele. Elevii lucrează pe rând la tastatură (schimbă rolurile la fiecare sarcină), compară rezultatul cu modelul și își prezintă alegerile.</p><p><b>Sarcina 1 (De bază, cu pași ghidați):</b> „Urmând pașii din fișă, scrieți titlul cu fontul Arial, dimensiunea 20, aldin, și centrați-l.” <b>Sarcina 2 (Consolidat, independent, adecvat scopului):</b> „Formatați singuri restul invitației astfel încât să fie ușor de citit de la distanță: alegeți fontul, dimensiunile, alinierea și spațierea paragrafelor și explicați-i colegului două dintre alegeri.”</p>"),
        D("<p><b>2.</b> Prezentați itemii cu alegere multiplă, având în vedere: categoria din care fac parte (după obiectivitatea evaluării); patru caracteristici/cerințe de proiectare; câte un astfel de item pentru secvențele A și B, cu enunțul și răspunsul așteptat (sau etapele de obținere a acestuia).</p>",
          15, BAREM_ITEMI("cu alegere multiplă"),
          "<p><b>Categorie:</b> itemi obiectivi. <b>Cerințe:</b> 1) premisa (enunțul) formulează clar o singură problemă și conține cea mai mare parte a informației; 2) există un singur răspuns corect sau cel mai bun, iar distractorii sunt plauzibili, construiți pe erori tipice ale elevilor; 3) variantele sunt omogene ca formă și lungime, fără indicii gramaticale, iar poziția răspunsului corect variază; 4) se evită variantele de tipul „toate/niciuna de mai sus” și negațiile din premisă; pot evalua și niveluri cognitive superioare (aplicare, analiză), nu doar memorare.</p><p><b>Item A:</b> „Ce valoare se obține prin eliminarea cifrelor impare ale numărului 3526? a) 26 b) 35 c) 62 d) 3526” – răspuns: a (distractori: păstrarea cifrelor impare, inversarea ordinii, numărul nemodificat).</p><p><b>Item B</b> (rezolvat la calculator): „Ce efect are combinația de taste Ctrl + E aplicată unui paragraf selectat în editorul de text din laborator? a) aliniere la stânga b) centrare c) aliniere la dreapta d) aliniere stânga-dreapta” – etape: se selectează un paragraf, se apasă combinația, se observă alinierea ⇒ răspuns: b (în aplicațiile uzuale, Ctrl + E centrează).</p>"),
    ]),
]))

# =====================================================================================================
# SIMULAREA 2
# =====================================================================================================
S2_A = tabel(["Competențe specifice (ilustrativ)", "Conținuturi"], ["2.3. Implementarea unor subprograme pentru prelucrarea șirurilor de caractere", "Șiruri de caractere: operații, metode uzuale, prelucrări pe cuvinte"])
S2_B = (tabel(["Competență specifică (ilustrativ)", "Domeniu", "Conținuturi"], ["3.2. Utilizarea formulelor și funcțiilor pentru prelucrarea datelor într-un registru de calcul", "Calcul tabelar", "Formule, referințe relative și absolute, funcții uzuale (SUM, AVERAGE, MAX, MIN, IF)"]) +
        tabel(["Nivel", "Descriptor (ilustrativ)"], ["De bază", "Elevul introduce, cu sprijin, formule simple și funcții uzuale, în pași ghidați"], ["Consolidat", "Elevul utilizează independent formule și funcții, inclusiv cu referințe absolute, pentru a rezolva o problemă dată"]))
SIMULARI.append(dict(id="s2", titlu="Simularea 2", tema="algoritmul lui Dijkstra, dispozitive de ieșire, subprogram pe cuvinte, secvență crescătoare în fișier, strategie la calcul tabelar, itemi de tip pereche",
    intro=REGULI, subiecte=[
    dict(titlu="Subiectul I", punctaj=30, itemi=[
        D("<p><b>1.</b> Prezentați algoritmul lui Dijkstra, având în vedere: descriere în limbaj natural și exemplificare a etapelor pentru graful orientat cu nodurile 1..4 și arcele (1,2) cost 4, (1,3) cost 1, (3,2) cost 2, (2,4) cost 1, (3,4) cost 5, cu sursa 1; aprecierea complexității; un exemplu de utilizare (enunț, descrierea soluției, implementare Python).</p>",
          15, BAREM_ALG,
          "<p><b>Descriere:</b> se păstrează pentru fiecare nod d[x] – costul celui mai bun drum găsit de la sursă (inițial 0 pentru sursă, ∞ pentru rest). De n ori: se alege nodul nefixat cu d minim și se fixează (costul lui este definitiv, pentru că toate costurile sunt nenegative); pentru fiecare arc (x, y) se <em>relaxează</em>: dacă d[x] + c(x, y) &lt; d[y], d[y] se actualizează.</p><p><b>Exemplificare:</b> d = (0, ∞, ∞, ∞). Se fixează 1: d[2] = 4, d[3] = 1. Se fixează 3 (d = 1): d[2] = min(4, 1 + 2) = 3, d[4] = 1 + 5 = 6. Se fixează 2 (d = 3): d[4] = min(6, 3 + 1) = 4. Se fixează 4. Rezultat: (0, 3, 1, 4).</p><p><b>Complexitate:</b> O(n²) în varianta cu matricea costurilor (n alegeri ale minimului, fiecare O(n)); cu un heap, O(m log n).</p><p><b>Aplicație. Enunț:</b> o rețea de n orașe cu m drumuri directe (cu timp de parcurgere); aflați timpul minim de la orașul 1 la orașul n (sau -1). <b>Soluție:</b> Dijkstra din nodul 1 pe graful neorientat (fiecare drum în ambele sensuri), apoi afișăm d[n].</p>",
          cod_model="""n, m = map(int, input().split())
INF = float("inf")
c = [[INF] * (n + 1) for _ in range(n + 1)]
for _ in range(m):
    x, y, t = map(int, input().split())
    c[x][y] = c[y][x] = min(c[x][y], t)
d = [INF] * (n + 1)
d[1] = 0
fix = [False] * (n + 1)
for _ in range(n):
    x = -1
    for i in range(1, n + 1):
        if not fix[i] and (x == -1 or d[i] < d[x]):
            x = i
    if d[x] == INF:
        break
    fix[x] = True
    for y in range(1, n + 1):
        if d[x] + c[x][y] < d[y]:
            d[y] = d[x] + c[x][y]
print(d[n] if d[n] < INF else -1)""", intrare="4 5\n1 2 4\n1 3 1\n3 2 2\n2 4 1\n3 4 5", asteptat="4"),
        D("<p><b>2.</b> Prezentați dispozitivele de ieșire ale unui sistem de calcul, precizând: funcția de bază; trei tipuri (denumire, parametru de performanță, valoare cu unitate); un tip de program și un tip de dispozitiv hardware asociate comunicării lor cu sistemul; două modalități prin care se realizează interacțiunea dintre aceste dispozitive și procesor/memorie.</p>",
          15, [("funcția de bază (direcția datelor: dinspre sistem spre exterior)", 2), ("trei tipuri (3 × 1 p)", 3), ("parametri (3 × 1 p)", 3), ("valori cu unități (3 × 1 p)", 3), ("program asociat", 1), ("dispozitiv hardware asociat", 1), ("două modalități de interacțiune (2 × 1 p)", 2)],
          "<p><b>Funcția de bază:</b> transformă datele prelucrate de sistemul de calcul în forme perceptibile sau utilizabile în exterior (imagine, text tipărit, sunet); fluxul de date este dinspre calculator spre exterior.</p>" + tabel(["Dispozitiv", "Parametru", "Exemplu"], ["monitor", "rezoluția / frecvența de reîmprospătare", "1920 × 1080 px / 144 Hz"], ["imprimantă", "viteza de tipărire / rezoluția", "20 ppm / 1200 DPI"], ["boxe", "puterea", "20 W"]) + "<p><b>Program asociat:</b> driverul dispozitivului (de exemplu driverul plăcii video sau al imprimantei). <b>Hardware asociat:</b> controlerul/adaptorul (placa video, placa de sunet) și interfața (HDMI, USB).</p><p><b>Modalități de interacțiune:</b> 1) întreruperi – dispozitivul semnalează că a terminat o operație sau că poate primi date (de exemplu imprimanta); 2) DMA / memorie video – datele se transferă direct din memorie către controler, fără intervenția procesorului pentru fiecare octet (alternativ: interogare periodică).</p>"),
    ]),
    dict(titlu="Subiectul al II-lea", punctaj=30, itemi=[
        D("""<p><b>1.</b> Subprogramul <code>numar_vocale</code> are un parametru, <b>c</b>, un „cuvânt” format din litere mici, și returnează numărul de vocale (a, e, i, o, u) din c. Exemplu: pentru <code>informatica</code> returnează 5.</p>
<p>Scrieți un program Python care citește un text cu cel mult 100 de „cuvinte” formate din litere mici, separate prin câte un spațiu, și obține în memorie o listă cu „cuvintele” care au cel puțin jumătate dintre litere vocale, în ordinea din text, apoi afișează elementele listei separate prin câte un spațiu, sau mesajul <code>nu exista</code>. Programul conține definiția subprogramului și apeluri utile.</p>
<p>Exemplu: pentru textul <code>ana are o idee frumoasa azi</code> se afișează <code>ana are o idee frumoasa azi</code>; pentru <code>tren strans</code> se afișează <code>nu exista</code>.</p>""",
          15, [("antetul subprogramului", 1), ("determinarea numărului de vocale", 3), ("returnarea rezultatului", 1), ("citirea textului și separarea cuvintelor", 2), ("condiția „cel puțin jumătate vocale”", 2), ("obținerea în memorie a listei", 2), ("apeluri utile", 1), ("afișarea / mesajul „nu exista”", 2), ("corectitudine sintactică globală", 1)],
          "<p><b>Condiția</b> „cel puțin jumătate vocale” se scrie fără împărțire reală: 2 · numar_vocale(c) ≥ len(c).</p>",
          cod_model="""def numar_vocale(c):
    k = 0
    for ch in c:
        if ch in "aeiou":
            k += 1
    return k


cuvinte = input().split()
rez = []
for c in cuvinte:
    if 2 * numar_vocale(c) >= len(c):
        rez.append(c)
if rez:
    print(*rez)
else:
    print("nu exista")""", intrare="ana are o idee frumoasa azi", asteptat="ana are o idee frumoasa azi"),
        D("<p><b>2.</b> Fișierul <code>date.in</code> conține un șir de cel mult 10<sup>6</sup> numere naturale (cel mult 9 cifre fiecare), separate prin spații. Se cere lungimea celei mai lungi secvențe de numere aflate pe poziții consecutive, ordonate strict crescător, și ultimul număr al acesteia (prima secvență, la egalitate). Proiectați un algoritm eficient ca timp și memorie; scrieți programul Python, descrieți metoda și justificați eficiența.</p><p>Exemplu: pentru <code>5 7 9 2 3 4 8 1</code> se afișează <code>4 8</code>.</p>",
          15, [("operații cu fișiere", 1), ("determinarea secvenței (parțial: câte 2 p pentru actualizarea lungimii curente și pentru reținerea maximului)", 6), ("algoritm eficient (o parcurgere, memorie constantă)", 2), ("afișarea datelor", 1), ("corectitudine sintactică globală", 1), ("descrierea metodei", 2), ("justificarea eficienței", 2)],
          "<p><b>Metoda:</b> parcurgem numerele o singură dată, reținând doar numărul anterior, lungimea secvenței curente și cea mai bună lungime găsită (cu ultimul ei element). Dacă numărul curent este mai mare decât cel anterior, secvența curentă crește; altfel începe una nouă de lungime 1. Actualizăm maximul doar la creștere strictă, ca să păstrăm prima secvență la egalitate. <b>Eficiență:</b> timp liniar (fiecare număr este prelucrat o dată), memorie constantă – numerele nu se memorează.</p>",
          cod_model="""with open("date.in") as f:
    v = f.read().split()
prec = None
cur = best = 0
ultim = None
for t in v:
    x = int(t)
    if prec is not None and x > prec:
        cur += 1
    else:
        cur = 1
    if cur > best:
        best, ultim = cur, x
    prec = x
print(best, ultim)""", fisiere={"date.in": "5 7 9 2 3 4 8 1\n"}, asteptat="4 8",
          nota="Pentru memorie strict constantă, fișierul se poate citi linie cu linie (sau pe bucăți), fără a păstra lista tuturor valorilor; varianta de mai sus păstrează lista de șiruri, ceea ce este acceptabil pentru 10<sup>6</sup> valori, dar la examen precizează diferența în justificare."),
    ]),
    dict(titlu="Subiectul al III-lea", punctaj=30, intro="<p>Secvențe <b>ilustrative</b>, pentru antrenament.</p><p><b>A</b> (Informatică, liceu):</p>" + S2_A + "<p><b>B</b> (Informatică și TIC, clasa a VII-a):</p>" + S2_B, itemi=[
        D("<p><b>1.</b> Pentru secvența B, prezentați aspecte ale strategiei didactice ținând cont de descriptorii de performanță (formă de organizare justificată; mijloc, metodă, activitate de învățare, scenariu cu activitatea profesorului și a elevilor; două sarcini corelate cu nivelurile).</p>",
          15, BAREM_STRAT,
          "<p><b>Forma:</b> activitate frontală urmată de lucru individual la calculator – frontal pentru descoperirea dirijată a diferenței dintre referințele relative și absolute, individual pentru exersarea în ritm propriu. <b>Mijloc:</b> registru de calcul „Excursia clasei” (cheltuieli în lei, curs valutar într-o celulă), videoproiector. <b>Metodă:</b> învățarea prin descoperire dirijată (problematizare). <b>Activitate:</b> calculul cheltuielilor în euro folosind cursul dintr-o singură celulă.</p><p><b>Scenariu.</b> Profesorul copiază în fața clasei formula <code>=B2/E1</code> în jos și întreabă de ce apar erori; conduce elevii, prin întrebări, la observația că referința la curs se „mută”; introduce notația <code>$E$1</code>. Elevii formulează regula, o aplică în registrul propriu, verifică rezultatele cu un calcul de mână pentru un rând și își corectează reciproc formula.</p><p><b>Sarcina 1 (De bază):</b> „Urmând pașii din fișă, calculați în celula B10 totalul cheltuielilor cu funcția SUM.” <b>Sarcina 2 (Consolidat):</b> „Calculați independent, în coloana C, valoarea în euro a fiecărei cheltuieli folosind cursul din E1, astfel încât formula să poată fi copiată în jos, iar în D afișați «mare» pentru cheltuielile peste 100 de euro și «mică» în rest.”</p>"),
        D("<p><b>2.</b> Prezentați itemii de tip pereche, având în vedere: categoria (după obiectivitate); patru caracteristici/cerințe de proiectare; câte un item pentru secvențele A și B, cu enunțul și răspunsul așteptat.</p>",
          15, BAREM_ITEMI("de tip pereche"),
          "<p><b>Categorie:</b> itemi obiectivi. <b>Cerințe:</b> 1) cele două liste (premise și răspunsuri) sunt omogene ca tip de conținut; 2) numărul de răspunsuri este mai mare decât al premiselor sau răspunsurile pot fi folosite de mai multe ori, ca să se reducă ghicirea prin eliminare; 3) instrucțiunile precizează clar criteriul asocierii și dacă un răspuns se poate folosi de mai multe ori; 4) listele sunt scurte (4–7 elemente), așezate pe aceeași pagină, iar răspunsurile sunt ordonate logic (alfabetic/numeric); testează eficient relații de tip termen–definiție, exemplu–concept.</p><p><b>Item A:</b> „Asociați fiecărei expresii din coloana A rezultatul ei din coloana B, pentru s = \"informatica\": 1. s[0:4] 2. s.find(\"ma\") 3. s.count(\"i\") 4. s[-3:]; B: a. 2 b. 5 c. info d. ica e. form” – răspuns: 1–c, 2–b, 3–a, 4–d.</p><p><b>Item B:</b> „Asociați fiecărei formule rezultatul afișat, știind că A1 = 4, A2 = 6, A3 = 8: 1. =SUM(A1:A3) 2. =AVERAGE(A1:A3) 3. =MAX(A1:A3) 4. =IF(A1>5;\"DA\";\"NU\"); a. 6 b. 8 c. 18 d. NU e. DA” – răspuns: 1–c, 2–a, 3–b, 4–d (se poate verifica introducând formulele în registru).</p>"),
    ]),
]))

# =====================================================================================================
# SIMULAREA 3
# =====================================================================================================
S3_A = tabel(["Competențe specifice (ilustrativ)", "Conținuturi"], ["2.2. Utilizarea subprogramelor pentru descompunerea unei probleme în subprobleme", "Subprograme: definire, parametri, valori returnate, apel"])
S3_B = (tabel(["Competență specifică (ilustrativ)", "Domeniu", "Conținuturi"], ["4.1. Aplicarea regulilor de siguranță în utilizarea internetului", "Societate digitală", "Parole sigure, protecția datelor personale, identificarea mesajelor înșelătoare (phishing)"]) +
        tabel(["Nivel", "Descriptor (ilustrativ)"], ["De bază", "Elevul identifică, cu sprijin, riscuri evidente într-un mesaj sau într-o parolă dată"], ["Consolidat", "Elevul identifică independent riscurile și propune măsuri de protecție adecvate situației"]))
SIMULARI.append(dict(id="s3", titlu="Simularea 3", tema="căutarea binară, rețele locale, subprogram pe matrice, cifra cea mai frecventă din fișier, strategie la siguranța online, itemi cu răspuns scurt",
    intro=REGULI, subiecte=[
    dict(titlu="Subiectul I", punctaj=30, itemi=[
        D("<p><b>1.</b> Prezentați algoritmul de căutare binară, având în vedere: descriere în limbaj natural și exemplificare a etapelor pentru căutarea valorilor 23 și 7 în lista (2, 5, 8, 12, 16, 23, 38, 56, 72, 91); aprecierea complexității; un exemplu de utilizare (enunț, descriere, implementare Python).</p>",
          15, BAREM_ALG,
          "<p><b>Descriere:</b> se aplică pe o listă sortată. Se păstrează intervalul de căutare [st, dr] (inițial toată lista); se compară valoarea căutată x cu elementul din mijloc, m = (st + dr) // 2: dacă sunt egale, căutarea se încheie cu succes; dacă x este mai mare, căutarea continuă în jumătatea dreaptă (st = m + 1), altfel în cea stângă (dr = m − 1). Dacă intervalul devine vid (st &gt; dr), valoarea nu există.</p><p><b>Exemplificare</b> (indici de la 0): x = 23: m = 4 (16 &lt; 23) ⇒ st = 5; m = 7 (56 &gt; 23) ⇒ dr = 6; m = 5 (23) ⇒ găsit pe poziția 5. x = 7: m = 4 (16) ⇒ dr = 3; m = 1 (5) ⇒ st = 2; m = 2 (8) ⇒ dr = 1 &lt; st ⇒ negăsit.</p><p><b>Complexitate:</b> intervalul se înjumătățește la fiecare pas ⇒ cel mult ⌊log₂ n⌋ + 1 comparații, O(log n).</p><p><b>Aplicație. Enunț:</b> se dă lista sortată a punctajelor de admitere și q punctaje; pentru fiecare, afișați câți candidați au punctaj strict mai mic. <b>Soluție:</b> căutăm binar prima poziție cu valoare ≥ punctaj – ea este chiar numărul cerut.</p>",
          cod_model="""def prima_poz(v, x):
    st, dr = 0, len(v)
    while st < dr:
        m = (st + dr) // 2
        if v[m] < x:
            st = m + 1
        else:
            dr = m
    return st


v = list(map(int, input().split()))
for x in map(int, input().split()):
    print(prima_poz(v, x), end=" ")
print()""", intrare="10 20 20 35 50 80\n20 5 100 35", asteptat="1 0 6 3"),
        D("<p><b>2.</b> Prezentați rețelele locale de calculatoare (LAN), precizând: funcția de bază; trei tipuri de dispozitive de rețea (denumire, parametru de performanță, valoare cu unitate); un tip de program și un tip de dispozitiv hardware asociate conectării unui calculator la rețea; două modalități prin care se realizează conectarea/comunicarea în rețea.</p>",
          15, [("funcția de bază", 2), ("trei dispozitive (3 × 1 p)", 3), ("parametri (3 × 1 p)", 3), ("valori cu unități (3 × 1 p)", 3), ("program asociat", 1), ("hardware asociat", 1), ("două modalități (2 × 1 p)", 2)],
          "<p><b>Funcția de bază:</b> interconectează calculatoare și alte dispozitive dintr-o zonă restrânsă (laborator, școală), pentru partajarea resurselor (fișiere, imprimante, conexiunea la Internet) și comunicare.</p>" + tabel(["Dispozitiv", "Parametru", "Exemplu"], ["switch", "viteza porturilor / numărul de porturi", "1 Gbps / 24 de porturi"], ["router", "debitul (throughput) / standardul Wi-Fi", "1 Gbps / Wi-Fi 6"], ["punct de acces (AP)", "debitul maxim al rețelei wireless", "1200 Mbps"]) + "<p><b>Program asociat:</b> driverul plăcii de rețea (și componenta de rețea a sistemului de operare – stiva TCP/IP). <b>Hardware asociat:</b> placa de rețea (NIC), cu fir sau wireless.</p><p><b>Modalități:</b> 1) conectare prin cablu (UTP cu conector RJ-45, topologie stea cu switch); 2) conectare fără fir (Wi-Fi), prin punct de acces, cu autentificare WPA2/WPA3. Comunicarea se face pe baza adreselor IP (atribuite manual sau automat prin DHCP) și MAC.</p>"),
    ]),
    dict(titlu="Subiectul al II-lea", punctaj=30, itemi=[
        D("""<p><b>1.</b> Subprogramul <code>suma_pare</code> are doi parametri: <b>n</b>, număr natural, și <b>v</b>, o listă cu n numere naturale; returnează suma elementelor pare din listă. Exemplu: pentru n = 4 și (3, 8, 2, 7) returnează 10.</p>
<p>Scrieți un program Python care citește m și n, apoi o matrice cu m linii și n coloane de numere naturale, apoi obține în memorie o listă cu indicii (de la 1) ai liniilor cu suma elementelor pare maximă, în ordine crescătoare, și o afișează, elementele fiind separate prin câte un spațiu. Programul conține definiția subprogramului și apeluri utile.</p>
<p>Exemplu: pentru m = 3, n = 3 și liniile <code>2 3 4</code> / <code>6 1 1</code> / <code>5 4 2</code> se afișează <code>1 2 3</code> (toate au suma elementelor pare 6).</p>""",
          15, [("antetul subprogramului", 1), ("calculul sumei elementelor pare", 3), ("returnarea rezultatului", 1), ("citirea matricei", 2), ("determinarea maximului", 3), ("obținerea în memorie a listei de indici", 2), ("apeluri utile", 1), ("afișare", 1), ("corectitudine sintactică globală", 1)],
          "<p><b>Idee:</b> calculăm o dată suma pentru fiecare linie (apelând subprogramul), apoi maximul, apoi colectăm indicii liniilor cu suma egală cu maximul.</p>",
          cod_model="""def suma_pare(n, v):
    s = 0
    for i in range(n):
        if v[i] % 2 == 0:
            s += v[i]
    return s


m, n = map(int, input().split())
sume = []
for _ in range(m):
    linie = list(map(int, input().split()))
    sume.append(suma_pare(n, linie))
mx = max(sume)
rez = [i + 1 for i in range(m) if sume[i] == mx]
print(*rez)""", intrare="3 3\n2 3 4\n6 1 1\n5 4 2", asteptat="1 2 3"),
        D("<p><b>2.</b> Fișierul <code>cifre.in</code> conține cel mult 10<sup>6</sup> numere naturale (cel mult 9 cifre fiecare). Afișați cifra care apare de cele mai multe ori în scrierea tuturor numerelor (cea mai mică, la egalitate) și numărul ei de apariții. Proiectați un algoritm eficient; scrieți programul Python, descrieți metoda și justificați eficiența.</p><p>Exemplu: pentru <code>121 30 7 1</code> se afișează <code>1 3</code>.</p>",
          15, [("operații cu fișiere", 1), ("determinarea cifrei (parțial: câte 2 p pentru extragerea cifrelor și pentru numărarea în vectorul de frecvență)", 6), ("algoritm eficient", 2), ("afișare", 1), ("corectitudine sintactică globală", 1), ("descrierea metodei", 2), ("justificarea eficienței", 2)],
          "<p><b>Metoda:</b> un vector de frecvență f cu 10 componente; pentru fiecare număr citit îi extragem cifrele (cu % 10 și // 10; atenție la numărul 0, care are cifra 0) și incrementăm f[cifra]. La final alegem prima cifră cu frecvența maximă. <b>Eficiență:</b> timp liniar în numărul total de cifre (cel mult 9 · 10<sup>6</sup>), memorie constantă (10 contoare).</p>",
          cod_model="""f = [0] * 10
with open("cifre.in") as fin:
    for linie in fin:
        for t in linie.split():
            x = int(t)
            if x == 0:
                f[0] += 1
            while x > 0:
                f[x % 10] += 1
                x //= 10
c = 0
for i in range(1, 10):
    if f[i] > f[c]:
        c = i
print(c, f[c])""", fisiere={"cifre.in": "121 30 7 1\n"}, asteptat="1 3"),
    ]),
    dict(titlu="Subiectul al III-lea", punctaj=30, intro="<p>Secvențe <b>ilustrative</b>, pentru antrenament.</p><p><b>A</b> (Informatică, liceu):</p>" + S3_A + "<p><b>B</b> (Informatică și TIC, gimnaziu):</p>" + S3_B, itemi=[
        D("<p><b>1.</b> Pentru secvența B, prezentați aspecte ale strategiei didactice ținând cont de descriptorii de performanță (formă de organizare justificată; mijloc, metodă, activitate, scenariu cu activitatea profesorului și a elevilor; două sarcini corelate cu nivelurile).</p>",
          15, BAREM_STRAT,
          "<p><b>Forma:</b> activitate pe grupe de 4. <b>Justificare:</b> identificarea riscurilor online presupune analiză și argumentare; în grup, elevii confruntă interpretări, iar cei la nivel De bază beneficiază de sprijinul colegilor, în timp ce rolurile (cititor, verificator, raportor, cronometror) asigură participarea tuturor. <b>Mijloc:</b> fișe cu capturi de ecran ale unor mesaje (reale, anonimizate) și liste de parole; videoproiector. <b>Metodă:</b> studiul de caz. <b>Activitate:</b> analiza unor mesaje și parole pentru a decide dacă sunt sigure.</p><p><b>Scenariu.</b> Profesorul prezintă un mesaj „Ai câștigat un telefon” și cere un vot rapid; formează grupele, distribuie fișele și criteriile (expeditor, link, urgență, date cerute), monitorizează, adresează întrebări de sprijin și conduce discuția finală. Elevii analizează cazurile, completează tabelul de indicii, formulează măsuri și le prezintă clasei.</p><p><b>Sarcina 1 (De bază, cu sprijin):</b> „Folosind lista de indicii din fișă, subliniați în mesajul 1 trei elemente care arată că este un mesaj înșelător.” <b>Sarcina 2 (Consolidat, independent):</b> „Pentru mesajul 2 și pentru parolele din tabel, explicați ce riscuri există și propuneți pentru fiecare o măsură de protecție potrivită.”</p>"),
        D("<p><b>2.</b> Prezentați itemii cu răspuns scurt (de completare), având în vedere: categoria (după obiectivitate); patru caracteristici/cerințe de proiectare; câte un item pentru secvențele A și B, cu enunțul și răspunsul așteptat.</p>",
          15, BAREM_ITEMI("cu răspuns scurt/de completare"),
          "<p><b>Categorie:</b> itemi semiobiectivi. <b>Cerințe:</b> 1) răspunsul așteptat este scurt (un cuvânt, un număr, o expresie) și unic sau cu variante clar precizate în barem; 2) spațiul liber se plasează spre finalul enunțului și nu se lasă prea multe spații libere într-o singură propoziție; 3) enunțul este formulat clar, astfel încât să nu poată fi completat corect doar pe baza indiciilor gramaticale; 4) se precizează unitatea de măsură/forma răspunsului, iar baremul enumeră toate răspunsurile acceptate; reduc ghicirea față de itemii obiectivi.</p><p><b>Item A:</b> „Completați: un subprogram care calculează aria unui dreptunghi de laturi a și b se definește în Python prin antetul <code>def arie(a, b):</code>, iar valoarea calculată se transmite apelantului prin instrucțiunea __________.” – răspuns: <code>return a * b</code> (se acceptă <code>return</code> urmat de expresia corectă).</p><p><b>Item B:</b> „Completați: o tentativă de a obține parole sau date bancare prin mesaje care imită o instituție de încredere se numește __________.” – răspuns: phishing.</p>"),
    ]),
]))
