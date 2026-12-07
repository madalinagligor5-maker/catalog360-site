from util import C, CO, T, P
from logica_01 import trace, puzzle

LECTII = []

CUM = """<div class="note"><b>Cum lucrezi aici:</b> 15 minute, o singură idee. 1) Citește <b>Ideea</b> (o frază). 2) Uită-te la exemplu și la ce afișează. 3) Fă exercițiile <b>în ordine</b> – primul e aproape gata, îl completezi; ultimul îl scrii singur(ă). Dacă te blochezi: deschide rezolvarea, citește-o, închide-o și scrie-o din nou fără să te uiți. Asta nu e „trișat”, așa se învață.</div>"""


def IDEE(t):
    return CUM + f"<div class='note warn'><b>Ideea într-o frază:</b> {t}</div>"


LECTII.append(dict(
    id="s1", nr="1", scurt="Ce este un program", titlu="Ce este un program și cum îl pornești",
    programa="De la zero: instrucțiuni, ordinea execuției, print",
    obiective=["un program = o listă de comenzi executate de sus în jos", "print afișează pe ecran", "textul se pune între ghilimele, numerele nu"],
    teorie=IDEE("Un program este o listă de comenzi pe care calculatorul le execută <b>pe rând, de sus în jos</b>, exact cum sunt scrise.") + """
<h3>Comanda print</h3><p><code>print(...)</code> înseamnă „scrie pe ecran ce e în paranteze”. Un <b>text</b> se pune între ghilimele; un <b>număr</b> sau un calcul se scrie fără ghilimele.</p>""" + CO('''print("Bună!")
print("Învăț Python")
print(7)
print(2 + 3)
print("2 + 3")''') + """
<p>Observă ultimele două linii: <code>2 + 3</code> fără ghilimele este un calcul (afișează 5); cu ghilimele este doar un text (afișează exact <code>2 + 3</code>).</p>
<p>Mai multe lucruri într-un singur print se despart prin virgulă; Python pune automat un spațiu între ele:</p>""" + CO('''print("Am", 30, "de ani")''') + """
<h3>Unde scrii programele</h3><p>Aici, pe pagină: scrii în editorul negru și apeși <b>Verifică</b>. Acasă, pe calculator, poți instala <b>Thonny</b> (gratuit, făcut pentru începători): scrii programul, apeși butonul verde ▶ și vezi rezultatul jos.</p>""",
    exercitii=[
        P("Completează print-ul", "ușor", "Programul trebuie să afișeze <code>Salut!</code>. Scrie textul între ghilimele.", 'print("Salut!")', "", start='print("")\n'),
        P("Trei linii", "ușor", "Afișează, pe trei linii, cuvintele <code>unu</code>, <code>doi</code>, <code>trei</code>. (Trei comenzi print, una sub alta.)", 'print("unu")\nprint("doi")\nprint("trei")', "", start='print("unu")\n'),
        P("Calculul, nu textul", "ușor", "Afișează rezultatul calculului 12 · 4 (în Python înmulțirea se scrie cu <code>*</code>). Trebuie să apară <code>48</code>.", 'print(12 * 4)', ""),
        puzzle("Pune liniile în ordine", "<p>Programul trebuie să afișeze, în ordine: <code>Start</code>, <code>pas 1</code>, <code>pas 2</code>, <code>Gata</code>. Trage liniile în ordinea bună.</p>",
               'print("Start")\nprint("pas 1")\nprint("pas 2")\nprint("Gata")', "", "Start\npas 1\npas 2\nGata"),
    ],
    quiz=[("Ce afișează <code>print(\"3 * 3\")</code>?", ["9", "3 * 3", "eroare", "33"], 1, "Între ghilimele e text: se afișează exact așa."),
          ("În ce ordine se execută comenzile?", ["aleator", "de jos în sus", "de sus în jos, pe rând", "toate deodată"], 2, "Pe rând, de sus în jos.")],
))

LECTII.append(dict(
    id="s2", nr="2", scurt="Greșelile nu sunt o problemă", titlu="Cum citești un mesaj de eroare (fără panică)",
    programa="De la zero: erori de sintaxă și de execuție",
    obiective=["mesajul de eroare îți spune linia și tipul greșelii", "cele 4 greșeli de început: ghilimele, paranteze, litere mari, spații"],
    teorie=IDEE("Când apare o eroare, calculatorul nu te ceartă – îți spune <b>pe ce linie</b> și <b>ce fel</b> de greșeală e. Citești ultima linie a mesajului.") +
    T(["Greșeala", "Exemplu greșit", "Corect", "Mesajul tipic"],
      ["lipsește o ghilimea", "<code>print(\"Salut)</code>", "<code>print(\"Salut\")</code>", "SyntaxError: unterminated string"],
      ["lipsește o paranteză", "<code>print(\"Salut\"</code>", "<code>print(\"Salut\")</code>", "SyntaxError: '(' was never closed"],
      ["literă mare greșită", "<code>Print(\"Salut\")</code>", "<code>print(\"Salut\")</code>", "NameError: name 'Print' is not defined"],
      ["spații la început de linie", "<code>  print(\"Salut\")</code>", "<code>print(\"Salut\")</code>", "IndentationError: unexpected indent"]) +
    "<p><b>Metoda:</b> 1) citește ultima linie a mesajului; 2) du-te la linia indicată (și la cea de deasupra); 3) caută una dintre cele 4 greșeli din tabel. Programatorii cu experiență fac și ei aceste greșeli zilnic – diferența e doar că le repară repede.</p>",
    exercitii=[
        P("Repară programul (1)", "ușor", "Programul are o greșeală. Repar-o, astfel încât să afișeze <code>Bună dimineața</code>.", 'print("Bună dimineața")', "", start='print("Bună dimineața)\n'),
        P("Repară programul (2)", "ușor", "Programul are două greșeli. Repară-le, astfel încât să afișeze <code>Ana</code> pe prima linie și <code>10</code> pe a doua.", 'print("Ana")\nprint(10)', "", start='Print("Ana")\nprint(10\n'),
        P("Repară programul (3)", "ușor", "Repară programul astfel încât să afișeze <code>5</code> și apoi <code>gata</code>.", 'print(2 + 3)\nprint("gata")', "", start='print(2 + 3)\n   print("gata")\n'),
    ],
    quiz=[("Ce înseamnă <code>NameError: name 'Print' is not defined</code>?", ["calculatorul e stricat", "ai scris un nume pe care Python nu îl cunoaște (aici: P mare)", "lipsește o ghilimea", "programul e prea lung"], 1, "Python face diferența între litere mari și mici."),
          ("Ce citești primul într-un mesaj de eroare?", ["prima linie", "ultima linie (tipul erorii) și numărul liniei", "nimic", "tot, de mai multe ori"], 1, "Ultima linie spune tipul; mai sus apare linia.")],
))

LECTII.append(dict(
    id="s3", nr="3", scurt="Variabile: cutii cu etichetă", titlu="Variabilele: cutii cu etichetă",
    programa="De la zero: variabile, atribuire",
    obiective=["o variabilă păstrează o valoare sub un nume", "semnul = înseamnă „pune în cutie”, nu „este egal”", "o valoare nouă o înlocuiește pe cea veche"],
    teorie=IDEE("O variabilă este o <b>cutie cu o etichetă</b>: <code>varsta = 30</code> înseamnă „pune 30 în cutia cu eticheta varsta”.") + CO('''varsta = 30
print(varsta)
varsta = 31          # cutia primește o valoare nouă; 30 dispare
print(varsta)
nume = "Maria"
print(nume, "are", varsta, "de ani")''') + """
<h3>Semnul = se citește de la dreapta la stânga</h3><p><code>x = x + 1</code> nu e o ecuație de la matematică. Se citește: <b>1)</b> calculez ce e în dreapta, cu valoarea de acum (dacă x e 5, dreapta e 6); <b>2)</b> pun rezultatul în cutia x. Acum x este 6.</p>""" + CO('''x = 5
x = x + 1
print(x)
x = x * 2
print(x)''') + """
<p><b>Nume bune:</b> litere mici, fără spații și fără diacritice, pot avea cifre (dar nu la început) și <code>_</code>: <code>nota</code>, <code>nota_finala</code>, <code>x2</code>. Alege nume care spun ce e în cutie.</p>""",
    exercitii=[
        trace("Urmărește cutiile", "<p>Completează valorile lui a și b după fiecare linie (rândul 1 = după prima linie). Fă-o întâi pe hârtie.</p>",
              "a = 4\nb = a + 1\na = b * 2\nb = a - b", ["a", "b"],
              "a = 4; b = 0; print(a, '-')\nb = a + 1; print(a, b)\na = b * 2; print(a, b)\nb = a - b; print(a, b)", nivel="ușor"),
        P("Prima ta variabilă", "ușor", "Pune în variabila <code>oras</code> textul <code>Iasi</code>, apoi afișează variabila.", 'oras = "Iasi"\nprint(oras)', "", start='oras = \nprint(oras)\n'),
        P("Mărește valoarea", "ușor", "Variabila <code>puncte</code> are valoarea 10. Adaugă o singură linie care o mărește cu 5, astfel încât programul să afișeze <code>15</code>.", 'puncte = 10\npuncte = puncte + 5\nprint(puncte)', "", start='puncte = 10\n# linia ta aici\nprint(puncte)\n'),
    ],
    quiz=[("Ce valoare are x după <code>x = 2</code>, <code>x = x + x</code>, <code>x = x + 1</code>?", ["3", "4", "5", "2"], 2, "2 → 4 → 5."),
          ("Ce înseamnă <code>nota = 9</code>?", ["nota este egal cu 9 (întrebare)", "pune 9 în cutia nota", "compară nota cu 9", "afișează 9"], 1, "= este atribuire.")],
))

LECTII.append(dict(
    id="s4", nr="4", scurt="Calcule", titlu="Calcule cu numere: + − * / // % **",
    programa="De la zero: operatori aritmetici",
    obiective=["cei 7 operatori de calcul", "diferența dintre / (cu virgulă) și // (fără rest)", "% = restul împărțirii – cel mai folosit operator la examen"],
    teorie=IDEE("Pe lângă + − * /, Python are <b>//</b> (câtul întreg) și <b>%</b> (restul) – exact ca la împărțirea cu rest din clasa a III-a.") +
    T(["Operator", "Ce face", "Exemplu", "Rezultat"], ["+", "adunare", "7 + 2", "9"], ["-", "scădere", "7 - 2", "5"], ["*", "înmulțire", "7 * 2", "14"], ["/", "împărțire (cu virgulă)", "7 / 2", "3.5"], ["//", "câtul întreg", "7 // 2", "3"], ["%", "restul", "7 % 2", "1"], ["**", "putere", "7 ** 2", "49"]) +
    "<p><b>Împărțirea cu rest:</b> 17 : 5 = 3 rest 2 ⇒ <code>17 // 5</code> este 3, <code>17 % 5</code> este 2. Python scrie virgula zecimală cu <b>punct</b>: 3.5.</p>" + CO('''print(17 // 5, 17 % 5)
print(10 % 2, 11 % 2)     # rest 0 = număr par, rest 1 = impar
print(345 % 10)           # ultima cifră
print(345 // 10)          # numărul fără ultima cifră
print(2 + 3 * 4, (2 + 3) * 4)''') +
    "<p>Ultimele trei rânduri sunt „trucuri” pe care le vei folosi tot timpul: <b>x % 2</b> spune dacă x e par, <b>x % 10</b> dă ultima cifră, <b>x // 10</b> taie ultima cifră. Ca la matematică, înmulțirea se face înaintea adunării; parantezele schimbă ordinea.</p>",
    exercitii=[
        P("Câtul și restul", "ușor", "Afișează, pe aceeași linie, câtul și restul împărțirii lui 100 la 7 (trebuie să apară <code>14 2</code>).", 'print(100 // 7, 100 % 7)', "", start='print(100 // 7, )\n'),
        P("Ultima cifră", "ușor", "Variabila n are valoarea 2027. Afișează ultima ei cifră, folosind <code>%</code>.", 'n = 2027\nprint(n % 10)', "", start='n = 2027\nprint()\n'),
        P("Minute în ore", "ușor", "Variabila m are valoarea 135 (minute). Afișează câte ore întregi și câte minute rămân: <code>2 15</code>.", 'm = 135\nprint(m // 60, m % 60)', "", start='m = 135\n'),
    ],
    quiz=[("Cât face <code>20 % 6</code>?", ["3", "2", "3.33", "0"], 1, "20 = 6·3 + 2, restul e 2."),
          ("Cum afli dacă n este par?", ["n / 2", "n % 2 == 0", "n // 2 == 1", "n * 2"], 1, "Restul împărțirii la 2 este 0.")],
))

LECTII.append(dict(
    id="s5", nr="5", scurt="Citirea datelor", titlu="Citirea datelor: input() dă mereu text",
    programa="De la zero: citirea datelor, conversia la int și float",
    obiective=["input() citește o linie scrisă de utilizator", "ce citește input() este TEXT", "int(...) transformă textul în număr"],
    teorie=IDEE("<code>input()</code> citește o linie, dar o dă <b>ca text</b>; dacă vrei să calculezi cu ea, o transformi în număr cu <code>int(input())</code>.") + """
<p>Până acum valorile erau scrise în program. La examen, datele vin „din afară”: le citești. În exercițiile de aici, datele apar în caseta <b>Intrare</b>, câte una pe linie.</p>""" +
    CO('''a = input()
b = input()
print(a + b)             # text + text = lipire''', intrare="2\n3") +
    "<p>Surpriză: 2 și 3 au dat <code>23</code>, pentru că erau texte și + le-a lipit. Soluția: <code>int(...)</code>.</p>" +
    CO('''a = int(input())
b = int(input())
print(a + b)''', intrare="2\n3") +
    "<p>Pentru numere cu virgulă folosești <code>float(input())</code>. Regula de examen: <b>afișezi doar ce se cere</b>, fără texte în plus de tipul „Rezultatul este”.</p>",
    exercitii=[
        P("Dublul", "ușor", "Se citește un număr întreg. Afișează dublul lui.", 'n = int(input())\nprint(n * 2)', "7", "0", "-12", start='n = int(input())\n'),
        P("Suma a două numere", "ușor", "Se citesc două numere întregi, câte unul pe linie. Afișează suma lor.", 'a = int(input())\nb = int(input())\nprint(a + b)', "2\n3", "-5\n5", "100\n250", start='a = int(input())\n'),
        P("Salut cu numele", "ușor", "Se citește un nume. Afișează <code>Salut, NUME</code> (de exemplu <code>Salut, Ana</code>). Indiciu: <code>print(\"Salut,\", nume)</code>.", 'nume = input()\nprint("Salut,", nume)', "Ana", "Ion"),
        P("Perimetrul pătratului", "ușor", "Se citește latura unui pătrat (număr întreg). Afișează perimetrul.", 'l = int(input())\nprint(4 * l)', "5", "12"),
    ],
    quiz=[("Ce afișează programul pentru intrările 4 și 5: <code>a = input()</code>, <code>b = input()</code>, <code>print(a + b)</code>?", ["9", "45", "eroare", "4 5"], 1, "Texte lipite."),
          ("Cum citești corect un număr întreg?", ["input(int)", "int(input())", "input() + 0", "number(input())"], 1, "int(input()).")],
))

LECTII.append(dict(
    id="s6", nr="6", scurt="Mai multe valori pe o linie", titlu="Mai multe valori pe aceeași linie",
    programa="De la zero: citirea mai multor valori, split",
    obiective=["input().split() desparte linia după spații", "map(int, ...) transformă fiecare bucată în număr", "formula de citit pe de rost"],
    teorie=IDEE("Când valorile sunt pe aceeași linie (<code>3 7</code>), folosești formula: <code>a, b = map(int, input().split())</code>.") + """
<p>Desfăcută pe bucăți: <code>input()</code> citește <code>"3 7"</code> → <code>.split()</code> o rupe la spații în <code>["3", "7"]</code> → <code>map(int, ...)</code> face din fiecare bucată un număr → <code>a, b =</code> le pune în două cutii. Nu trebuie s-o înțelegi complet acum: <b>învaț-o ca pe o formulă</b>.</p>""" +
    CO('''a, b = map(int, input().split())
print(a * b)''', intrare="3 7") + CO('''x, y, z = map(int, input().split())    # trei valori
print(x + y + z)''', intrare="1 2 3") + "<p>Câte variabile scrii în stânga, atâtea valori trebuie să fie pe linie.</p>",
    exercitii=[
        P("Produsul", "ușor", "Pe o linie sunt două numere întregi. Afișează produsul lor.", 'a, b = map(int, input().split())\nprint(a * b)', "3 7", "10 0", "-2 8", start='a, b = map(int, input().split())\n'),
        P("Media a trei note", "ușor", "Pe o linie sunt trei note. Afișează media lor (cu virgulă, așa cum o dă <code>/</code>).", 'a, b, c = map(int, input().split())\nprint((a + b + c) / 3)', "9 10 8", "6 6 6"),
    ],
    quiz=[("Ce dă <code>\"5 9\".split()</code>?", ["5 9", "[\"5\", \"9\"]", "14", "[5, 9]"], 1, "O listă de texte."),
          ("Ce trebuie să scrii pentru 2 numere pe o linie?", ["a, b = input()", "a, b = map(int, input().split())", "a = int(input()), b", "split(a, b)"], 1, "Formula.")],
))

LECTII.append(dict(
    id="s7", nr="7", scurt="Decizii: if / else", titlu="Decizii: dacă… atunci… altfel",
    programa="De la zero: structura alternativă, comparații",
    obiective=["if = „dacă”, else = „altfel”", "== compară, = atribuie", "liniile din interior se scriu cu 4 spații mai la dreapta"],
    teorie=IDEE("<code>if</code> alege între două drumuri: <b>dacă</b> condiția e adevărată, se execută liniile de sub if; <b>altfel</b>, cele de sub else.") +
    CO('''nota = int(input())
if nota >= 5:
    print("promovat")
else:
    print("corigent")
print("gata")''', intrare="7") +
    T(["Comparație", "Înseamnă"], ["a == b", "a este egal cu b (două semne!)"], ["a != b", "a este diferit de b"], ["a &lt; b, a &gt; b", "mai mic, mai mare"], ["a &lt;= b, a &gt;= b", "mai mic sau egal, mai mare sau egal"]) +
    """<p><b>Trei reguli de scriere:</b> 1) după condiție pui <code>:</code>; 2) liniile care aparțin lui if/else se scriu cu 4 spații mai la dreapta (tasta Tab); 3) linia <code>print("gata")</code>, scrisă la margine, nu mai ține de else – se execută mereu.</p>
<div class="note warn"><b>Capcana nr. 1:</b> <code>if x = 5:</code> e greșit (= pune în cutie). Pentru comparație: <code>if x == 5:</code>.</div>""",
    exercitii=[
        P("Par sau impar", "ușor", "Se citește un număr întreg. Afișează <code>par</code> sau <code>impar</code>. Indiciu: <code>n % 2 == 0</code>.", 'n = int(input())\nif n % 2 == 0:\n    print("par")\nelse:\n    print("impar")', "4", "7", "0", start='n = int(input())\nif n % 2 == 0:\n    print("par")\n'),
        P("Cel mai mare", "ușor", "Se citesc două numere întregi pe o linie. Afișează-l pe cel mai mare.", 'a, b = map(int, input().split())\nif a > b:\n    print(a)\nelse:\n    print(b)', "3 9", "10 2", "5 5"),
        puzzle("Decizia în ordine", "<p>Programul citește vârsta și afișează <code>major</code> sau <code>minor</code>. Ordonează liniile (indentarea contează!).</p>",
               'v = int(input())\nif v >= 18:\n    print("major")\nelse:\n    print("minor")', "20\n", "major"),
    ],
    quiz=[("Ce afișează pentru x = 3: <code>if x > 5: print(\"A\")</code> / <code>else: print(\"B\")</code>?", ["A", "B", "A B", "nimic"], 1, "3 > 5 e fals."),
          ("Cum verifici că x este egal cu 10?", ["if x = 10:", "if x == 10:", "if x equals 10:", "if (x = 10)"], 1, "Două semne.")],
))

LECTII.append(dict(
    id="s8", nr="8", scurt="Mai multe ramuri: elif, and, or", titlu="Mai multe variante: elif, and, or",
    programa="De la zero: decizii multiple, operatori logici",
    obiective=["elif = „altfel, dacă”", "and = ambele condiții; or = cel puțin una", "Python verifică ramurile de sus în jos și o execută doar pe prima adevărată"],
    teorie=IDEE("Când sunt mai mult de două variante, pui între if și else câte un <code>elif</code> („altfel, dacă”); se execută <b>doar prima</b> ramură adevărată.") +
    CO('''nota = int(input())
if nota >= 9:
    print("foarte bine")
elif nota >= 7:
    print("bine")
elif nota >= 5:
    print("suficient")
else:
    print("insuficient")''', intrare="8") +
    "<p>Pentru 8: prima condiție (8 ≥ 9) e falsă, a doua (8 ≥ 7) e adevărată ⇒ „bine”, și restul nu se mai verifică.</p><h3>and, or</h3>" +
    CO('''x = 15
print(x > 10 and x < 20)    # ambele adevărate
print(x < 0 or x > 100)     # niciuna adevărată
print(x % 3 == 0 and x % 5 == 0)''') + "<p><code>True</code> = adevărat, <code>False</code> = fals.</p>",
    exercitii=[
        P("Semnul numărului", "ușor", "Se citește un număr întreg. Afișează <code>pozitiv</code>, <code>negativ</code> sau <code>zero</code>.", 'n = int(input())\nif n > 0:\n    print("pozitiv")\nelif n < 0:\n    print("negativ")\nelse:\n    print("zero")', "5", "-3", "0", start='n = int(input())\nif n > 0:\n    print("pozitiv")\nelif n < 0:\n    \nelse:\n    \n'),
        P("În interval", "ușor", "Se citește un număr întreg. Afișează <code>DA</code> dacă este între 1 și 10 (inclusiv), altfel <code>NU</code>.", 'n = int(input())\nif n >= 1 and n <= 10:\n    print("DA")\nelse:\n    print("NU")', "1", "10", "11", "0"),
        P("Divizibil cu 3 sau cu 5", "mediu", "Se citește un număr natural. Afișează <code>DA</code> dacă se împarte exact la 3 sau la 5, altfel <code>NU</code>.", 'n = int(input())\nif n % 3 == 0 or n % 5 == 0:\n    print("DA")\nelse:\n    print("NU")', "9", "10", "7", "15"),
    ],
    quiz=[("Ce afișează programul de note pentru 9?", ["foarte bine", "bine", "foarte bine și bine", "suficient"], 0, "Doar prima ramură adevărată."),
          ("Cât e <code>5 > 3 and 2 > 4</code>?", ["True", "False", "eroare", "5"], 1, "A doua e falsă, deci and e fals.")],
))

LECTII.append(dict(
    id="s9", nr="9", scurt="Repetiție: for", titlu="Repetiția cu for: „fă de n ori”",
    programa="De la zero: structura repetitivă cu număr cunoscut de pași, range",
    obiective=["for i in range(n) repetă de n ori", "range(1, n + 1) dă 1, 2, …, n", "tiparul sumă: s = 0 înainte, s = s + … în buclă, print după"],
    teorie=IDEE("<code>for i in range(1, 6):</code> înseamnă „pentru i = 1, 2, 3, 4, 5, fă liniile de dedesubt”.") +
    CO('''for i in range(1, 6):
    print(i)''') + "<p><code>range(1, 6)</code> se oprește <b>înainte</b> de 6. Ca să ajungi la n, scrii <code>range(1, n + 1)</code>.</p><h3>Tiparul SUMĂ (îl vei folosi peste tot)</h3>" +
    CO('''n = int(input())
s = 0                      # 1) cutia pentru sumă pornește de la 0
for i in range(1, n + 1):
    s = s + i              # 2) adaug pe rând fiecare număr
print(s)                   # 3) afișez DUPĂ buclă (la margine)''', intrare="4") +
    "<p>Pentru 4: s ia valorile 0 → 1 → 3 → 6 → 10. Dacă scrii print-ul cu 4 spații (în buclă), afișează la fiecare pas – greșeală frecventă.</p>",
    exercitii=[
        trace("Urmărește suma", "<p>Completează i și s după fiecare trecere prin buclă, pentru n = 4.</p>", "s = 0\nfor i in range(1, 5):\n    s = s + i", ["i", "s"], "s = 0\nfor i in range(1, 5):\n    s = s + i\n    print(i, s)", nivel="ușor"),
        P("De la 1 la n", "ușor", "Se citește n. Afișează numerele de la 1 la n, câte unul pe linie.", 'n = int(input())\nfor i in range(1, n + 1):\n    print(i)', "3", "5", "1", start='n = int(input())\nfor i in range(1, ):\n    print(i)\n'),
        P("Suma până la n", "ușor", "Se citește n. Afișează suma 1 + 2 + … + n.", 'n = int(input())\ns = 0\nfor i in range(1, n + 1):\n    s = s + i\nprint(s)', "4", "10", "1", start='n = int(input())\ns = 0\nfor i in range(1, n + 1):\n    \nprint(s)\n'),
        P("Câte sunt pare", "mediu", "Se citește n, apoi n numere întregi, câte unul pe linie. Afișează câte dintre ele sunt pare. (Tiparul NUMĂRARE: c = 0, apoi c = c + 1 când condiția e adevărată.)", 'n = int(input())\nc = 0\nfor i in range(n):\n    x = int(input())\n    if x % 2 == 0:\n        c = c + 1\nprint(c)', "4\n2\n7\n10\n3", "3\n1\n3\n5", start='n = int(input())\nc = 0\nfor i in range(n):\n    x = int(input())\n    # dacă x e par, mărește c\nprint(c)\n'),
    ],
    quiz=[("Ce numere dă <code>range(2, 5)</code>?", ["2, 3, 4, 5", "2, 3, 4", "3, 4, 5", "2, 5"], 1, "Se oprește înainte de 5."),
          ("Unde pui <code>s = 0</code> la o sumă?", ["în buclă", "înainte de buclă", "după buclă", "nicăieri"], 1, "Altfel s-ar reseta la fiecare pas.")],
))

LECTII.append(dict(
    id="s10", nr="10", scurt="Repetiție: while", titlu="Repetiția cu while: „cât timp”",
    programa="De la zero: structura repetitivă condiționată, cifrele unui număr",
    obiective=["while repetă cât timp condiția e adevărată", "ceva din buclă trebuie să schimbe condiția (altfel nu se oprește)", "tiparul CIFRE: n % 10 și n // 10"],
    teorie=IDEE("<code>while</code> repetă <b>cât timp</b> condiția e adevărată; îl folosești când nu știi dinainte de câte ori.") +
    CO('''n = 4072
while n > 0:
    print(n % 10)      # ultima cifră
    n = n // 10        # o tai''') +
    "<p>Fiecare trecere taie o cifră: 4072 → 407 → 40 → 4 → 0, iar la 0 condiția devine falsă și bucla se oprește. <b>Dacă uiți <code>n = n // 10</code></b>, n nu se schimbă niciodată și programul nu se mai oprește (pe pagină se oprește singur după 8 secunde).</p>" +
    CO('''n = 4072
s = 0
while n > 0:
    s = s + n % 10     # tiparul sumă + tiparul cifre
    n = n // 10
print(s)'''),
    exercitii=[
        trace("Urmărește cifrele", "<p>Completează n și s după fiecare trecere, pentru n = 352.</p>", "n = 352\ns = 0\nwhile n > 0:\n    s = s + n % 10\n    n = n // 10", ["n", "s"], "n = 352; s = 0\nwhile n > 0:\n    s = s + n % 10\n    n = n // 10\n    print(n, s)", nivel="ușor"),
        P("Numărul de cifre", "ușor", "Se citește un număr natural nenul. Afișează câte cifre are.", 'n = int(input())\nc = 0\nwhile n > 0:\n    c = c + 1\n    n = n // 10\nprint(c)', "4072", "7", "100000", start='n = int(input())\nc = 0\nwhile n > 0:\n    c = c + 1\n    # taie ultima cifră\nprint(c)\n'),
        P("Suma cifrelor", "ușor", "Se citește un număr natural. Afișează suma cifrelor lui.", 'n = int(input())\ns = 0\nwhile n > 0:\n    s = s + n % 10\n    n = n // 10\nprint(s)', "2026", "9", "0"),
    ],
    quiz=[("Ce se întâmplă dacă în buclă nu se schimbă n?", ["se oprește singură", "nu se mai oprește", "dă eroare imediat", "se execută o dată"], 1, "Condiția rămâne mereu adevărată."),
          ("Cât e 4072 // 10?", ["407", "2", "407.2", "40"], 0, "Taie ultima cifră.")],
))

LECTII.append(dict(
    id="s11", nr="11", scurt="Liste", titlu="Listele: mai multe valori într-o singură cutie",
    programa="De la zero: liste – creare, acces, parcurgere",
    obiective=["o listă păstrează mai multe valori, în ordine", "pozițiile încep de la 0", "parcurgerea cu for x in lista"],
    teorie=IDEE("O listă este un <b>șir de cutii numerotate de la 0</b>: <code>note = [9, 7, 10]</code>; <code>note[0]</code> este 9.") +
    CO('''note = [9, 7, 10, 8]
print(note[0], note[3])     # prima și ultima
print(len(note))            # câte elemente
note.append(6)              # adaug la final
print(note)
for x in note:              # „pentru fiecare x din listă”
    print(x * 2)''') +
    "<h3>Citirea unei liste de pe o linie</h3><p>Formula (verișoara celei din lecția 6): <code>v = list(map(int, input().split()))</code>.</p>" +
    CO('''v = list(map(int, input().split()))
print(sum(v), max(v), min(v))''', intrare="4 8 1 9"),
    exercitii=[
        P("Primul și ultimul", "ușor", "Pe o linie sunt mai multe numere. Afișează primul și ultimul. Indiciu: ultimul este <code>v[len(v) - 1]</code> (sau <code>v[-1]</code>).", 'v = list(map(int, input().split()))\nprint(v[0], v[-1])', "4 8 1 9", "5", "3 2"),
        P("Suma fără sum()", "mediu", "Pe o linie sunt mai multe numere. Afișează suma lor, folosind tiparul SUMĂ cu for (fără funcția sum – la examen trebuie să știi să o faci și singur(ă)).", 'v = list(map(int, input().split()))\ns = 0\nfor x in v:\n    s = s + x\nprint(s)', "4 8 1 9", "10", "-1 1", start='v = list(map(int, input().split()))\ns = 0\nfor x in v:\n    \nprint(s)\n'),
        P("Câte peste 5", "mediu", "Pe o linie sunt note. Afișează câte sunt mai mari sau egale cu 5.", 'v = list(map(int, input().split()))\nc = 0\nfor x in v:\n    if x >= 5:\n        c = c + 1\nprint(c)', "4 8 1 9 5", "1 2", "10 10"),
    ],
    quiz=[("Ce e <code>[5, 6, 7][1]</code>?", ["5", "6", "7", "eroare"], 1, "Pozițiile încep de la 0."),
          ("Cum afli câte elemente are lista v?", ["v.count()", "len(v)", "size(v)", "v.length"], 1, "len(v).")],
))

LECTII.append(dict(
    id="s12", nr="12", scurt="Funcții (subprograme)", titlu="Funcțiile: o rețetă cu nume",
    programa="De la zero: subprograme – definire, parametri, return",
    obiective=["def definește o funcție (o rețetă)", "parametrii = ingredientele; return = rezultatul", "funcția nu face nimic până nu o apelezi"],
    teorie=IDEE("O funcție este o <b>rețetă cu nume</b>: o scrii o dată cu <code>def</code>, apoi o folosești de câte ori vrei. La Subiectul al II-lea, punctul 1 cere exact o funcție.") +
    CO('''def dublu(x):          # rețeta „dublu”, cu ingredientul x
    return x * 2        # rezultatul

print(dublu(5))         # apelez rețeta cu 5
print(dublu(21))
a = dublu(3) + 1
print(a)''') +
    "<p><b>return</b> trimite rezultatul înapoi, acolo unde funcția a fost apelată; după return, funcția se oprește. O funcție poate avea mai mulți parametri: <code>def suma(a, b): return a + b</code>.</p>" +
    CO('''def suma_cifre(n):
    s = 0
    while n > 0:
        s = s + n % 10
        n = n // 10
    return s

print(suma_cifre(2026), suma_cifre(99))''') +
    "<div class='note'><b>Felicitări:</b> ai toate pietrele de bază. Pasul următor: <a href='logica'>Atelierul de logică</a> (cum gândești o problemă) în paralel cu <a href='python#l2'>Python, de la lecția 2</a> (aceleași lucruri, mai în detaliu). Lecțiile 0 și 1 din Python le poți citi ca recapitulare.</div>",
    exercitii=[
        P("Completează funcția", "ușor", "Completează funcția <code>patrat</code>, care întoarce pătratul numărului primit. Programul citește un număr și afișează pătratul lui.", 'def patrat(x):\n    return x * x\n\nn = int(input())\nprint(patrat(n))', "5", "-3", "0", start='def patrat(x):\n    return \n\nn = int(input())\nprint(patrat(n))\n'),
        P("Maximul a două numere", "ușor", "Scrie funcția <code>maxim(a, b)</code>, care întoarce cel mai mare dintre a și b (fără funcția max). Programul citește două numere pe o linie și afișează <code>maxim(a, b)</code>.", 'def maxim(a, b):\n    if a > b:\n        return a\n    return b\n\na, b = map(int, input().split())\nprint(maxim(a, b))', "3 9", "10 2", "4 4", start='def maxim(a, b):\n    # scrie aici\n\na, b = map(int, input().split())\nprint(maxim(a, b))\n'),
        P("Este par?", "mediu", "Scrie funcția <code>par(n)</code>, care întoarce <code>True</code> dacă n este par, altfel <code>False</code>. Programul citește un număr și afișează rezultatul funcției.", 'def par(n):\n    return n % 2 == 0\n\nn = int(input())\nprint(par(n))', "4", "7"),
    ],
    quiz=[("Ce afișează: <code>def f(x): return x + 1</code> apoi <code>print(f(f(1)))</code>?", ["2", "3", "1", "eroare"], 1, "f(1) = 2, f(2) = 3."),
          ("Ce face return?", ["afișează pe ecran", "trimite rezultatul înapoi și oprește funcția", "repetă funcția", "citește date"], 1, "print afișează, return întoarce.")],
))
