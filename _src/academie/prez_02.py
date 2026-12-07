from util import C, CO, T
from prez_01 import ALG

LECTII = []

LECTII.append(ALG("p5", "5", "Parcurgerea în lățime (BFS)", "Prezentarea parcurgerii în lățime a unui graf (BFS)", "Programa cap. 3: BFS, DFS",
    "<p>Pornind dintr-un nod s, BFS vizitează nodurile în ordinea distanței (număr de muchii) față de s. Se folosește o <b>coadă</b>: inițial conține s (marcat vizitat); la fiecare pas se extrage primul nod din coadă și se adaugă la finalul cozii toți vecinii lui nevizitați, care se marchează și primesc distanța nodului extras + 1. Parcurgerea se încheie când coada se golește.</p>",
    "<p>Graf: muchiile [1,2], [1,3], [2,4], [3,4], [4,5], vecinii în ordine crescătoare, s = 1. Coada: (1) → extrag 1, adaug 2, 3 → (2, 3) → extrag 2, adaug 4 → (3, 4) → extrag 3 (4 e deja vizitat) → extrag 4, adaug 5 → extrag 5. Ordinea: 1 2 3 4 5; distanțele: 0, 1, 1, 2, 3.</p>",
    "<p>O(n + m) cu liste de adiacență (fiecare nod intră o dată în coadă, fiecare muchie este examinată de două ori); O(n²) cu matrice de adiacență.</p>",
    "<p><b>Enunț:</b> o rețea de n calculatoare și m legături directe; aflați numărul minim de legături prin care trece un mesaj de la calculatorul a la b (sau -1). <b>Soluție:</b> BFS din a; răspunsul este distanța lui b. Coada se implementează cu o listă și un indice al primului element neprelucrat (fără module).</p>",
    """n, m = map(int, input().split())
L = [[] for _ in range(n + 1)]
for _ in range(m):
    x, y = map(int, input().split())
    L[x].append(y)
    L[y].append(x)
a, b = map(int, input().split())
d = [-1] * (n + 1)
d[a] = 0
q, h = [a], 0
while h < len(q):
    x = q[h]
    h += 1
    for y in L[x]:
        if d[y] == -1:
            d[y] = d[x] + 1
            q.append(y)
print(d[b])""", "5 5\n1 2\n1 3\n2 4\n3 4\n4 5\n1 5",
    "<p>Prezentați <b>parcurgerea în adâncime (DFS)</b>: descriere, exemplificare pe același graf, complexitate și o aplicație (numărul de componente conexe).</p>",
    "<p><b>Descriere:</b> din nodul curent se merge la primul vecin nevizitat, recursiv (sau cu o stivă); când un nod nu mai are vecini nevizitați se revine la nodul din care s-a ajuns în el. <b>Exemplu:</b> 1 → 2 → 4 → 3 (revenire) → 5 ⇒ 1 2 4 3 5. <b>Complexitate:</b> O(n + m). <b>Aplicație:</b> componente conexe – pornesc un DFS din fiecare nod nevizitat și număr pornirile.</p>"))

LECTII.append(ALG("p6", "6", "Roy-Floyd", "Prezentarea algoritmului Roy-Floyd (drumuri minime între toate perechile)", "Programa cap. 3: algoritmul Roy-Floyd, Roy-Warshall",
    "<p>Se pornește de la matricea costurilor d (0 pe diagonală, ∞ unde nu există arc). Pentru fiecare nod k (bucla <b>exterioară</b>), se încearcă pentru toate perechile (i, j) îmbunătățirea drumului folosind k ca nod intermediar: dacă d[i][k] + d[k][j] &lt; d[i][j], atunci d[i][j] = d[i][k] + d[k][j]. După etapa k, d[i][j] este costul minim al drumurilor care au ca noduri intermediare doar noduri din {1, …, k}.</p>",
    "<p>Arcele 1→2 (3), 2→3 (2), 3→4 (1), 4→1 (2), 1→4 (7). k = 1: 4→2 devine 2 + 3 = 5; k = 2: 1→3 devine 3 + 2 = 5, 4→3 devine 5 + 2 = 7; k = 3: 1→4 devine 5 + 1 = 6 (mai bun decât 7), 2→4 devine 3; k = 4: 2→1 devine 3 + 2 = 5, 3→1 devine 1 + 2 = 3, 3→2 devine 3 + 3 = 6.</p>",
    "<p>O(n³) timp (trei bucle imbricate), O(n²) memorie.</p>",
    "<p><b>Enunț:</b> n orașe și m drumuri cu sens unic și lungime; pentru q perechi (a, b) afișați distanța minimă sau -1. <b>Soluție:</b> Roy-Floyd o singură dată, apoi fiecare întrebare se rezolvă direct din matrice.</p>",
    """n, m = map(int, input().split())
INF = float("inf")
d = [[0 if i == j else INF for j in range(n + 1)] for i in range(n + 1)]
for _ in range(m):
    x, y, c = map(int, input().split())
    d[x][y] = min(d[x][y], c)
for k in range(1, n + 1):
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            if d[i][k] + d[k][j] < d[i][j]:
                d[i][j] = d[i][k] + d[k][j]
q = int(input())
for _ in range(q):
    a, b = map(int, input().split())
    print(d[a][b] if d[a][b] < INF else -1)""", "4 5\n1 2 3\n2 3 2\n3 4 1\n4 1 2\n1 4 7\n3\n1 4\n2 1\n4 3",
    "<p>Prezentați <b>Roy-Warshall</b> (matricea drumurilor): descriere, exemplificare, complexitate și o aplicație (verificarea dacă un graf orientat este tare conex).</p>",
    "<p><b>Descriere:</b> pe matricea de adiacență 0/1, pentru k = 1..n, pentru toate (i, j): dacă a[i][k] = 1 și a[k][j] = 1, atunci a[i][j] = 1. La final a[i][j] = 1 ⇔ există drum de la i la j. <b>Complexitate:</b> O(n³). <b>Aplicație:</b> graful este tare conex ⇔ matricea finală are 1 în toate pozițiile din afara diagonalei.</p>"))

LECTII.append(ALG("p7", "7", "Kruskal și Prim", "Prezentarea algoritmului lui Kruskal (arbore parțial de cost minim)", "Programa cap. 3: algoritmii lui Prim și Kruskal",
    "<p>Pentru un graf neorientat, conex și ponderat, se sortează muchiile crescător după cost; se parcurg în această ordine și o muchie se adaugă în arbore dacă unește două noduri aflate (încă) în componente diferite – altfel ar forma un ciclu. Componentele se țin cu un vector de „tați” (fiecare nod indică spre reprezentantul componentei lui); la adăugarea unei muchii, cele două componente se unesc. Algoritmul se oprește după n − 1 muchii.</p>",
    "<p>Muchii (cost): 3-6 (2), 4-5 (6), 1-2 (7), 1-3 (9), 5-6 (9), 2-3 (10), 3-4 (11), 1-6 (14), 2-4 (15). Se adaugă 3-6, 4-5, 1-2, 1-3, 5-6 (5 muchii = n − 1 pentru n = 6); 2-3 ar închide ciclul 1-2-3. Cost total: 33.</p>",
    "<p>O(m log m) pentru sortare + aproape O(m) pentru verificările de componentă (cu comprimarea drumului).</p>",
    "<p><b>Enunț:</b> trebuie legate prin cablu n clădiri; se cunosc costurile a m legături posibile. Care este costul minim pentru ca toate clădirile să fie conectate? <b>Soluție:</b> arborele parțial de cost minim, cu Kruskal.</p>",
    """def rad(x):
    while t[x] != x:
        t[x] = t[t[x]]
        x = t[x]
    return x


n, m = map(int, input().split())
muchii = []
for _ in range(m):
    x, y, c = map(int, input().split())
    muchii.append((c, x, y))
muchii.sort()
t = list(range(n + 1))
cost = 0
for c, x, y in muchii:
    a, b = rad(x), rad(y)
    if a != b:
        t[a] = b
        cost += c
print(cost)""", "6 9\n1 2 7\n1 3 9\n1 6 14\n2 3 10\n2 4 15\n3 4 11\n3 6 2\n4 5 6\n5 6 9",
    "<p>Prezentați <b>algoritmul lui Prim</b>: descriere, exemplificare pe același graf din nodul 1, complexitate, aceeași aplicație.</p>",
    "<p><b>Descriere:</b> arborele crește dintr-un nod; se reține pentru fiecare nod din afară costul celei mai ieftine muchii spre arbore; la fiecare pas se adaugă nodul cu acest cost minim și se actualizează costurile vecinilor lui. <b>Exemplu:</b> 1 → 2 (7) → 3 (9) → 6 (2) → 5 (9) → 4 (6), cost 33. <b>Complexitate:</b> O(n²) cu matrice (O(m log n) cu heap).</p>"))

LECTII.append(ALG("p8", "8", "Greedy: spectacole", "Prezentarea metodei Greedy pe problema spectacolelor", "Programa cap. 4: metoda Greedy",
    "<p>Greedy construiește soluția alegând la fiecare pas varianta care pare cea mai bună în acel moment, fără să revină asupra alegerilor. Pentru numărul maxim de spectacole care nu se suprapun: se sortează spectacolele după <b>ora de sfârșit</b>; se alege primul, apoi, parcurgând lista, se alege orice spectacol care începe după (sau exact când) se termină ultimul ales. Criteriul este corect: alegând spectacolul care se termină cel mai devreme, rămâne cel mai mult timp pentru celelalte.</p>",
    "<p>(1,4), (3,5), (0,6), (5,7), (3,9), (5,9), (6,10), (8,11), (8,12), (2,14), (12,16) – deja ordonate după sfârșit. Aleg (1,4); (3,5) începe la 3 &lt; 4 – sar; … (5,7) ✓; (8,11) ✓; (12,16) ✓ ⇒ 4 spectacole.</p>",
    "<p>O(n log n) pentru sortare + O(n) pentru selecție.</p>",
    "<p><b>Enunț:</b> o sală de curs poate găzdui o singură activitate odată; se dau n activități (început, sfârșit). Câte activități se pot programa? <b>Soluție:</b> exact algoritmul de mai sus.</p>",
    """n = int(input())
a = []
for _ in range(n):
    s, f = map(int, input().split())
    a.append((f, s))            # sortăm după sfârșit
a.sort()
cnt, ultim = 0, -1
for f, s in a:
    if s >= ultim:
        cnt += 1
        ultim = f
print(cnt)""", "5\n600 660\n630 700\n660 720\n700 800\n720 780",
    "<p>Prezentați metoda Greedy pe problema <b>rucsacului fracționar</b>: descriere, exemplificare (capacitate 50; obiecte (60, 10), (100, 20), (120, 30)), complexitate, aplicație.</p>",
    "<p><b>Descriere:</b> obiectele se sortează descrescător după valoare/greutate; se iau întregi cât timp încap, iar din primul care nu încape se ia fracțiunea care umple rucsacul. <b>Exemplu:</b> rapoarte 6, 5, 4 ⇒ primele două întregi (160), 20/30 din al treilea (80) ⇒ 240. <b>Complexitate:</b> O(n log n). Observație: pentru rucsacul 0/1 greedy NU este corect – se folosește programarea dinamică.</p>"))

LECTII.append(ALG("p9", "9", "Programare dinamică: subșir crescător", "Prezentarea metodei programării dinamice (subșirul crescător maximal)", "Programa cap. 4: metoda programării dinamice",
    "<p>Programarea dinamică rezolvă o problemă prin subprobleme <b>suprapuse</b>, fiecare rezolvată o singură dată și memorată. Pentru subșirul strict crescător de lungime maximă: L[i] = lungimea celui mai lung subșir crescător care se <em>termină</em> cu v[i]; L[i] = 1 + max{L[j] : j &lt; i, v[j] &lt; v[i]} (1 dacă nu există un astfel de j). Rezultatul este max L[i]. Pentru reconstituire se memorează și poziția precedentă.</p>",
    "<p>v = (5, 2, 8, 6, 3, 6, 9, 7): L = (1, 1, 2, 2, 2, 3, 4, 4) – de exemplu L[6] (valoarea 6, poziția 6) = 1 + L[5] (valoarea 3) = 3; L[7] (9) = 1 + L[6] = 4. Lungimea maximă 4, un subșir: 2, 3, 6, 9.</p>",
    "<p>O(n²) timp, O(n) memorie (există și o variantă O(n log n) cu căutare binară).</p>",
    "<p><b>Enunț:</b> se dau înălțimile a n turnuri de cuburi; aflați cel mai lung șir de turnuri, în ordinea dată, cu înălțimi strict crescătoare, și afișați-l. <b>Soluție:</b> L și prec ca mai sus, apoi reconstituirea de la poziția maximului înapoi.</p>",
    """n = int(input())
v = list(map(int, input().split()))
L = [1] * n
prec = [-1] * n
for i in range(n):
    for j in range(i):
        if v[j] < v[i] and L[j] + 1 > L[i]:
            L[i] = L[j] + 1
            prec[i] = j
i = L.index(max(L))
sir = []
while i != -1:
    sir.append(v[i])
    i = prec[i]
print(max(L))
print(*sir[::-1])""", "8\n5 2 8 6 3 6 9 7",
    "<p>Prezentați programarea dinamică pe problema <b>triunghiului de numere</b> (suma maximă de la vârf la bază): descriere, exemplificare, complexitate, aplicație.</p>",
    "<p><b>Descriere:</b> S[i][j] = T[i][j] + max(S[i+1][j], S[i+1][j+1]), calculat de jos în sus; răspunsul este S[0][0]. <b>Complexitate:</b> O(n²) pentru n linii. <b>Aplicație:</b> drumul de cost maxim într-o piramidă de bonusuri într-un joc.</p>"))
