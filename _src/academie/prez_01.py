from util import C, CO, T

LECTII = []

STRUCT = """<div class="note"><b>Structura care aduce cele 15 puncte</b> (după baremul modelului 2027): descrierea etapelor – cum se <em>extinde/modifică</em> o soluție parțială și cum se <em>trece</em> la următoarea (3 p) · exemplificarea pe datele cerute (3 p) · complexitatea (1 p) · enunțul unei probleme (1 p) · descrierea soluției (2 p) · implementarea în Python (5 p).</div>"""


def ALG(id, nr, scurt, titlu, programa, descriere, exemplu, complexitate, aplicatie, cod, intrare, tema_propusa, rezolvare_propusa):
    return dict(id=id, nr=nr, scurt=scurt, titlu=titlu, programa=programa,
                teorie=STRUCT + f"<h3>Descriere</h3>{descriere}<h3>Exemplificare</h3>{exemplu}<h3>Complexitate</h3>{complexitate}<h3>Aplicație</h3>{aplicatie}",
                titlu_rezolvate="Implementarea aplicației (verificată)",
                rezolvate=[dict(titlu="Implementare Python", cod=cod, intrare=intrare)],
                exercitii=[dict(tip="aplicatie", titlu="Scrie tu o prezentare", enunt=tema_propusa, model=rezolvare_propusa,
                                criterii=["descrierea spune cum se extinde o soluție parțială și cum se trece la următoarea (sau pașii principali)", "exemplificarea arată pașii pe datele cerute, nu doar rezultatul", "complexitatea este precizată și justificată într-o frază", "am o problemă concretă, cu enunț", "am descris soluția în limbaj natural", "implementarea Python este completă (citire, prelucrare, afișare) și folosește doar builtins/math"])])


LECTII.append(dict(id="p0", nr="0", scurt="Cum se scrie o prezentare", titlu="Cum se scrie o prezentare la Subiectul I",
    programa="Modelul oficial 2027, Subiectul I: „Prezentați un algoritm…” (15 p) și „Prezentați [o temă de sisteme de calcul/TIC]…” (15 p)",
    obiective=["structura fixă a răspunsului, pe puncte din barem", "cât să scrii (o pagină bine organizată, nu un eseu)", "cum iei puncte parțiale"],
    teorie=STRUCT + """
<h3>Șablonul de răspuns pentru „Prezentați un algoritm…”</h3><ol>
<li><b>Ideea în 1–2 fraze</b> (metoda: backtracking, Divide et impera, greedy, programare dinamică, parcurgere…).</li>
<li><b>Descrierea etapelor</b>: ce reprezintă o soluție, cum începe, ce se face la un pas, când se oprește. Pentru generare (backtracking) spune explicit <em>cum se extinde o soluție parțială</em> și <em>cum se trece la soluția următoare</em> – baremul punctează separat aceste două aspecte.</li>
<li><b>Exemplificarea</b> pe datele din enunț: pașii, nu doar rezultatul (tabel sau listă numerotată).</li>
<li><b>Complexitatea</b>: O(…) + o frază de justificare.</li>
<li><b>Aplicația</b>: enunț scurt și clar → descrierea soluției în 3–5 rânduri → program Python complet (citire, prelucrare, afișare), doar cu builtins/io/math.</li></ol>
<h3>Șablonul pentru „Prezentați [o temă TIC]…”</h3>
<p>Cerințele sunt enumerate cu liniuță; răspunde <b>în aceeași ordine, cu aceleași titluri</b>, iar la „trei exemple…” fă un tabel (denumire – parametru – valoare cu unitate). Fiecare element cerut valorează de obicei 1 p, deci numără-le înainte să predai.</p>
<div class="note warn"><b>Pentru ADHD:</b> scrie întâi pe ciornă titlurile cerute (scheletul), bifează-le pe măsură ce le completezi și nu începe aplicația înainte de a avea descrierea și exemplul. Timp-țintă: 25–30 de minute pe o prezentare.</div>""",
    quiz=[("Câte puncte are implementarea aplicației într-o prezentare de algoritm (modelul 2027)?", ["1", "2", "3", "5"], 3, "5 p, din 15."),
          ("Ce două aspecte punctează separat baremul la descrierea unui algoritm de generare?", ["viteza și memoria", "extinderea soluției parțiale și trecerea la soluția următoare", "titlul și concluzia", "numele autorului și anul"], 1, "Câte 1 p fiecare la o descriere parțial corectă."),
          ("La „trei exemple de dispozitive, cu un parametru și o valoare”, cel mai sigur format este:", ["un paragraf lung", "un tabel denumire – parametru – valoare cu unitate", "o listă de nume", "un desen"], 1, "Fiecare celulă corectă = 1 p.")]))

LECTII.append(ALG("p1", "1", "Generarea permutărilor", "Prezentarea algoritmului de generare a permutărilor (backtracking)", "Programa cap. 3 (*): generare sistematică; cap. 4: Backtracking",
    "<p>O permutare a mulțimii {1, …, n} se construiește ca șir x[1], …, x[n] de valori distincte. <b>Extinderea soluției parțiale:</b> pe poziția curentă k se pune cea mai mică valoare nefolosită încă (marcată într-un vector <code>folosit</code>); dacă k = n, soluția este completă și se afișează, altfel se trece la poziția k + 1. <b>Trecerea la soluția următoare:</b> pe poziția curentă se încearcă următoarea valoare nefolosită; dacă nu mai există, valoarea se eliberează (se demarchează) și se revine la poziția k − 1. Permutările rezultă în ordine lexicografică.</p>",
    "<p>Pentru n = 3: (1) → (1, 2) → (1, 2, 3) <b>soluție</b>; la poziția 3 nu mai există valori ⇒ revin la poziția 2: 2 → 3: (1, 3) → (1, 3, 2) <b>soluție</b>; revin până la poziția 1: 1 → 2: (2, 1, 3), (2, 3, 1), apoi (3, 1, 2), (3, 2, 1).</p>",
    "<p>Există n! permutări, iar fiecare se construiește în O(n) (cu verificarea valorilor folosite prin vector) ⇒ O(n · n!) – exponențial; aplicabil pentru n mic (n ≤ 10).</p>",
    "<p><b>Enunț:</b> n elevi (n ≤ 8), numerotați 1..n, trebuie așezați pe un rând de scaune; elevii a și b nu pot sta alături. Câte așezări sunt posibile? <b>Soluție:</b> generăm permutările cu backtracking și, ca o condiție de continuare suplimentară, nu permitem ca a și b să fie pe poziții consecutive; numărăm soluțiile complete.</p>",
    """def bt():
    global cnt
    if len(x) == n:
        cnt += 1
        return
    for v in range(1, n + 1):
        if not folosit[v]:
            if x and {x[-1], v} == {a, b}:
                continue                 # a și b ar sta alături
            folosit[v] = True
            x.append(v)
            bt()
            x.pop()
            folosit[v] = False


n, a, b = map(int, input().split())
x, folosit, cnt = [], [False] * (n + 1), 0
bt()
print(cnt)""", "4 1 2",
    "<p>Prezentați algoritmul de generare a <b>aranjamentelor</b> de n elemente luate câte k: descriere și exemplificare pentru primele 6 aranjamente de 4 luate câte 2, complexitate și o aplicație (de exemplu: câte coduri de k cifre distincte, fără 0 pe prima poziție, se pot forma cu cifrele date).</p>",
    "<p><b>Descriere:</b> ca la permutări, dar soluția este completă la k poziții: extinderea pune pe poziția curentă cea mai mică valoare nefolosită; trecerea la următoarea încearcă valoarea nefolosită următoare, iar la epuizare se revine. <b>Exemplu</b> (4, 2): 12, 13, 14, 21, 23, 24. <b>Complexitate:</b> A(n, k) = n!/(n − k)! soluții, fiecare O(k). <b>Aplicație:</b> codurile de k cifre distincte cu prima cifră nenulă – backtracking cu condiția suplimentară x[1] ≠ 0, numărând soluțiile.</p>"))

LECTII.append(ALG("p2", "2", "Generarea submulțimilor", "Prezentarea algoritmului de generare a submulțimilor", "Programa cap. 3 (*): generare sistematică",
    "<p>Submulțimile nevide ale lui {1, …, n} se generează ca șiruri strict crescătoare x[1] &lt; x[2] &lt; … &lt; x[k], cu k variabil; <b>fiecare soluție parțială este și o soluție</b>. <b>Extinderea:</b> după afișarea soluției curente, se adaugă pe poziția următoare cea mai mică valoare mai mare decât ultima. <b>Trecerea la următoarea:</b> dacă nu se mai poate adăuga (ultima valoare este n), se elimină ultimul element și se mărește cel dinaintea lui.</p>",
    "<p>n = 3: {1}, {1, 2}, {1, 2, 3}; nu se mai poate extinde ⇒ se elimină 3 și se mărește 2: {1, 3}; se elimină ⇒ {2}, {2, 3}, {3}. Total 7 = 2³ − 1.</p>",
    "<p>2ⁿ − 1 submulțimi nevide, fiecare afișată în O(n) ⇒ O(n · 2ⁿ).</p>",
    "<p><b>Enunț:</b> se dau n obiecte cu greutăți (n ≤ 15) și o capacitate G; câte submulțimi de obiecte au greutatea totală exact G? <b>Soluție:</b> generăm submulțimile în ordinea de mai sus, transmițând suma parțială; tăiem ramurile în care suma depășește G (condiție de continuare) și numărăm submulțimile cu suma G.</p>",
    """def bt(start, suma):
    global cnt
    for i in range(start, n):
        if suma + g[i] <= G:
            if suma + g[i] == G:
                cnt += 1
            bt(i + 1, suma + g[i])


n, G = map(int, input().split())
g = list(map(int, input().split()))
cnt = 0
bt(0, 0)
print(cnt)""", "5 10\n2 3 5 7 8",
    "<p>Prezentați generarea <b>produsului cartezian</b> A₁ × A₂ × … × Aₖ (de exemplu toate șirurile de k biți): descriere, exemplificare pentru {0, 1}³, complexitate, aplicație.</p>",
    "<p><b>Descriere:</b> fiecare poziție i primește pe rând toate valorile mulțimii Aᵢ; extinderea pune pe poziția curentă prima valoare, trecerea la soluția următoare avansează valoarea de pe ultima poziție care mai are valori, resetând pozițiile de după ea. <b>Exemplu:</b> 000, 001, 010, 011, 100, … 111. <b>Complexitate:</b> |A₁| · … · |Aₖ| soluții, fiecare O(k). <b>Aplicație:</b> șirurile de n biți fără doi de 1 alăturați (condiție de continuare: nu pun 1 după 1).</p>"))

LECTII.append(ALG("p3", "3", "Sortarea prin selecție și bulelor", "Prezentarea unei metode de sortare (selecția minimului, metoda bulelor)", "Programa cap. 3 (*): metode de sortare",
    "<p><b>Selecția minimului:</b> la pasul i (i = 0 … n − 2), se caută minimul dintre elementele v[i], …, v[n−1] și se interschimbă cu v[i]; după pasul i, primele i + 1 elemente sunt pe pozițiile lor finale. <b>Metoda bulelor:</b> se parcurge repetat lista și se interschimbă oricare două elemente vecine aflate în ordine greșită; după fiecare trecere, cel mai mare element neașezat ajunge la final; dacă o trecere nu face nicio interschimbare, lista este sortată.</p>",
    "<p>Selecție pe (5, 2, 9, 1, 7): pas 1 → (1, 2, 9, 5, 7); pas 2 → neschimbat; pas 3 → (1, 2, 5, 9, 7); pas 4 → (1, 2, 5, 7, 9). Bule: trecerea 1 → (2, 5, 1, 7, 9); trecerea 2 → (2, 1, 5, 7, 9); trecerea 3 → (1, 2, 5, 7, 9); trecerea 4 fără interschimbări ⇒ stop.</p>",
    "<p>Ambele: O(n²) comparații în cazul cel mai defavorabil; bulele cu oprire timpurie fac O(n) pe o listă deja sortată.</p>",
    "<p><b>Enunț:</b> se citesc n elevi (nume și medie); afișați-i în ordinea descrescătoare a mediei, iar la egalitate alfabetic. <b>Soluție:</b> sortare prin selecție pe o listă de perechi, cu o funcție de comparare: elevul a este „înaintea” lui b dacă are media mai mare sau aceeași medie și numele mai mic.</p>",
    """def inainte(a, b):
    return a[1] > b[1] or (a[1] == b[1] and a[0] < b[0])


n = int(input())
v = []
for _ in range(n):
    nume, medie = input().split()
    v.append((nume, float(medie)))
for i in range(n - 1):
    k = i
    for j in range(i + 1, n):
        if inainte(v[j], v[k]):
            k = j
    v[i], v[k] = v[k], v[i]
for nume, medie in v:
    print(nume, medie)""", "4\nDan 8.5\nAna 9.25\nIon 8.5\nEla 7",
    "<p>Prezentați <b>sortarea prin numărare</b> (cu listă de frecvențe): descriere, exemplificare pentru (3, 1, 4, 1, 5, 3), complexitate, aplicație (de exemplu sortarea notelor unei clase).</p>",
    "<p><b>Descriere:</b> se construiește f[x] = numărul de apariții ale valorii x, într-o singură parcurgere; apoi se parcurg valorile posibile crescător și fiecare x se scrie de f[x] ori. <b>Exemplu:</b> f[1] = 2, f[3] = 2, f[4] = 1, f[5] = 1 ⇒ 1 1 3 3 4 5. <b>Complexitate:</b> O(n + V), V = numărul de valori posibile. <b>Aplicație:</b> notele 1–10 ale unei clase, afișate crescător.</p>"))

LECTII.append(ALG("p4", "4", "Euclid și ciurul lui Eratostene", "Prezentarea algoritmului lui Euclid și a ciurului lui Eratostene", "Programa cap. 3 (*): divizibilitate, algoritmul lui Euclid, ciurul lui Eratostene",
    "<p><b>Euclid (prin împărțiri):</b> cât timp b ≠ 0, perechea (a, b) se înlocuiește cu (b, a mod b); când b devine 0, cmmdc este a. Se bazează pe proprietatea cmmdc(a, b) = cmmdc(b, a mod b). <b>Ciurul lui Eratostene:</b> se marchează toate numerele 2..n ca posibil prime; pentru fiecare i de la 2 cu i·i ≤ n care a rămas nemarcat, se marchează ca neprime multiplii lui i, începând de la i·i; numerele rămase sunt prime.</p>",
    "<p>Euclid pentru (252, 105): 252 = 2·105 + 42 → (105, 42); 105 = 2·42 + 21 → (42, 21); 42 = 2·21 + 0 → (21, 0) ⇒ cmmdc = 21. Ciur pentru n = 30: i = 2 taie 4, 6, …, 30; i = 3 taie 9, 15, 21, 27; i = 5 taie 25; 7·7 &gt; 30 ⇒ stop; rămân 2, 3, 5, 7, 11, 13, 17, 19, 23, 29.</p>",
    "<p>Euclid: O(log min(a, b)) împărțiri. Ciur: O(n log log n) timp, O(n) memorie.</p>",
    "<p><b>Enunț:</b> se citesc n și n perechi de numere; pentru fiecare pereche afișați fracția a/b în formă ireductibilă. <b>Soluție:</b> pentru fiecare pereche calculăm d = cmmdc(a, b) cu Euclid și afișăm a/d și b/d.</p>",
    """def cmmdc(a, b):
    while b != 0:
        a, b = b, a % b
    return a


n = int(input())
for _ in range(n):
    a, b = map(int, input().split())
    d = cmmdc(a, b)
    print(f"{a // d}/{b // d}")""", "3\n84 36\n7 13\n10 100",
    "<p>Prezentați <b>exponențierea rapidă</b>: descriere, exemplificare pentru 3¹³, complexitate, aplicație (de exemplu ultimele 3 cifre ale lui aⁿ pentru n foarte mare).</p>",
    "<p><b>Descriere:</b> se scrie exponentul în baza 2; cât timp n &gt; 0: dacă n este impar, rezultatul se înmulțește cu baza curentă; baza se ridică la pătrat; n se împarte la 2. <b>Exemplu:</b> 13 = 1101₂ ⇒ 3¹³ = 3¹ · 3⁴ · 3⁸. <b>Complexitate:</b> O(log n) înmulțiri. <b>Aplicație:</b> aⁿ mod 1000 pentru n ≤ 10¹⁸, cu reducere modulo la fiecare înmulțire.</p>"))
