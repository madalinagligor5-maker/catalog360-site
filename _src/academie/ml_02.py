from util import C, CO, T, P
from ml_01 import PREZ, REG

LECTII = []

LECTII.append(dict(
    id="n6", nr="6", scurt="KNN", titlu="Algoritmul k-Nearest Neighbors (KNN)",
    programa="Programa cap. 7: învățare supervizată, clasificare, algoritmul KNN",
    obiective=["distanța euclidiană (și Manhattan)", "votul majoritar al celor k vecini", "alegerea lui k și influența scalării", "prezentarea algoritmului ca la Subiectul I"],
    teorie=REG + """<p>KNN nu „antrenează” un model: memorează exemplele. Pentru un punct nou: <b>1)</b> calculează distanța până la fiecare exemplu de antrenare – euclidiană d = √Σ(aᵢ − bᵢ)² (sau Manhattan Σ|aᵢ − bᵢ|); <b>2)</b> alege cei k cei mai apropiați; <b>3)</b> clasa prezisă este clasa majoritară printre ei (pentru regresie – media valorilor lor). k mic ⇒ model sensibil la zgomot (supraînvățare); k mare ⇒ frontieră netedă (subînvățare); k impar evită egalitățile la două clase. Atributele trebuie scalate.</p>""" + PREZ + """
<h3>Model de prezentare</h3><p><b>Descriere:</b> pentru punctul de clasificat se calculează distanța până la fiecare exemplu cunoscut; exemplele se ordonează după distanță; se iau primele k și se numără clasele lor; se alege clasa cu cele mai multe voturi (la egalitate – de exemplu clasa vecinului celui mai apropiat). <b>Exemplificare:</b> A: (1, 1), (2, 1), (3, 2); B: (4, 4), (5, 4), (4, 5); punctul (4, 3), k = 3: distanțe 1 [B (4,4)], √2 [A (3,2)], √2 [B (5,4)], 2 [B (4,5)], … ⇒ vecinii B, A, B ⇒ clasa B. <b>Complexitate:</b> O(n · d) pentru distanțe + O(n log n) pentru sortare, la fiecare predicție (n exemple, d atribute). <b>Aplicație:</b> stabilirea profilului recomandat unui elev pe baza notelor elevilor din anii anteriori.</p>""",
    titlu_rezolvate="Aplicația, implementată", rezolvate=[dict(titlu="Clasificare KNN", cod="import math\nn, k = map(int, input().split())\ndate = []\nfor _ in range(n):\n    x, y, c = input().split()\n    date.append((float(x), float(y), c))\npx, py = map(float, input().split())\nd = sorted((math.sqrt((x - px) ** 2 + (y - py) ** 2), c) for x, y, c in date)\nvot = {}\nfor dist, c in d[:k]:\n    vot[c] = vot.get(c, 0) + 1\nprint(max(sorted(vot), key=lambda c: vot[c]))", intrare="6 3\n1 1 A\n2 1 A\n3 2 A\n4 4 B\n5 4 B\n4 5 B\n4 3")],
    exercitii=[
        P("Cei k vecini", "mediu", "Pe prima linie n și k, apoi n linii <code>x y clasa</code>, apoi punctul <code>x y</code>. Afișează cei k cei mai apropiați vecini (distanță euclidiană; la distanțe egale, în ordinea din intrare), câte unul pe linie: <code>x y clasa distanța</code> (distanța cu 3 zecimale; x, y ca întregi), apoi clasa majoritară (la egalitate de voturi, clasa primului vecin dintre cele la egalitate).",
          "import math\nn, k = map(int, input().split())\ndate = []\nfor i in range(n):\n    x, y, c = input().split()\n    date.append((int(x), int(y), c, i))\npx, py = map(int, input().split())\nd = sorted(date, key=lambda t: (math.dist((t[0], t[1]), (px, py)), t[3]))[:k]\nvot = {}\nfor x, y, c, _ in d:\n    print(x, y, c, f'{math.dist((x, y), (px, py)):.3f}')\n    vot[c] = vot.get(c, 0) + 1\nm = max(vot.values())\nprint(next(c for _, _, c, _ in d if vot[c] == m))",
          "6 3\n1 1 A\n2 1 A\n3 2 A\n4 4 B\n5 4 B\n4 5 B\n4 3", "4 1\n0 0 X\n10 10 Y\n0 1 X\n9 9 Y\n8 8", "4 2\n0 0 P\n2 0 Q\n0 3 P\n5 5 Q\n1 0"),
        P("Distanța Manhattan", "ușor", "Pe două linii, două puncte cu același număr de coordonate întregi. Afișează distanța euclidiană (3 zecimale) și distanța Manhattan.",
          "import math\na = list(map(int, input().split()))\nb = list(map(int, input().split()))\nprint(f'{math.sqrt(sum((a[i] - b[i]) ** 2 for i in range(len(a)))):.3f}', sum(abs(a[i] - b[i]) for i in range(len(a))))",
          "0 0\n3 4", "1 2 3\n4 6 3", "-1 5\n2 1"),
    ],
    quiz=[("Ce se întâmplă cu k = 1?", ["model foarte simplu", "model foarte sensibil la zgomot (risc de supraînvățare)", "nu funcționează", "devine regresie"], 1, "Urmărește fiecare punct."),
          ("De ce se scalează atributele la KNN?", ["ca să fie întregi", "ca atributele cu valori mari să nu domine distanța", "ca să fie mai puține", "nu e necesar"], 1, "Distanța depinde de scară."),
          ("Ce „învață” KNN la antrenare?", ["coeficienții unei drepte", "nimic – memorează exemplele", "un arbore", "centroizi"], 1, "Calculul are loc la predicție.")],
))

LECTII.append(dict(
    id="n7", nr="7", scurt="K-means", titlu="Algoritmul K-means (clusterizare)",
    programa="Programa cap. 7: învățare nesupervizată, clusterizare, algoritmul K-means",
    obiective=["pașii algoritmului: atribuire și recalcularea centroizilor", "criteriul de oprire", "limitele: alegerea lui k, inițializarea, forme necirculare", "prezentarea ca la Subiectul I"],
    teorie=REG + PREZ + """
<h3>Model de prezentare</h3><p><b>Descriere:</b> se aleg k centroizi inițiali (de exemplu k puncte din date). Se repetă: <b>1) atribuire</b> – fiecare punct intră în grupul centroidului celui mai apropiat; <b>2) actualizare</b> – fiecare centroid devine media punctelor din grupul lui. Algoritmul se oprește când atribuirile nu se mai schimbă (sau după un număr maxim de iterații). <b>Exemplificare</b> (o dimensiune): valorile 1, 2, 3, 8, 9, 10, 25, k = 2, centroizi inițiali 1 și 9. Iterația 1: {1, 2, 3} → centroid 2; {8, 9, 10, 25} → centroid 13. Iterația 2: 8 este la 6 de 2 și la 5 de 13 ⇒ grupurile nu se schimbă ⇒ stop. <b>Complexitate:</b> O(n · k · d) pe iterație (n puncte, d atribute), înmulțit cu numărul de iterații. <b>Limite:</b> k trebuie ales dinainte, rezultatul depinde de centroizii inițiali, grupurile găsite sunt „rotunde”, valorile extreme influențează media. <b>Aplicație:</b> gruparea elevilor după ore de studiu și note pentru activități diferențiate.</p>""",
    titlu_rezolvate="Aplicația, implementată", rezolvate=[dict(titlu="K-means în plan", cod="def dist2(p, q):\n    return (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2\n\n\npuncte = [(1, 1), (1.5, 2), (3, 4), (5, 7), (3.5, 5), (4.5, 5), (3.5, 4.5)]\nc = [puncte[0], puncte[3]]          # centroizi inițiali\ngrup = None\nwhile True:\n    nou = [min(range(len(c)), key=lambda j: dist2(p, c[j])) for p in puncte]\n    if nou == grup:\n        break\n    grup = nou\n    for j in range(len(c)):\n        g = [p for p, gj in zip(puncte, grup) if gj == j]\n        c[j] = (sum(p[0] for p in g) / len(g), sum(p[1] for p in g) / len(g))\nprint(grup)\nprint([(round(x, 2), round(y, 2)) for x, y in c])")],
    exercitii=[
        P("K-means pe o axă", "mediu", "Pe prima linie n și k, pe a doua n valori întregi, pe a treia k centroizi inițiali (distincți). Aplică K-means până când atribuirile nu se mai schimbă (la distanțe egale, punctul merge la centroidul cu indicele cel mai mic; un grup gol își păstrează centroidul). Afișează numărul de iterații, apoi centroizii finali (2 zecimale), apoi pentru fiecare valoare indicele grupului (de la 0).",
          "n, k = map(int, input().split())\nv = list(map(int, input().split()))\nc = list(map(float, input().split()))\ngrup = None\nit = 0\nwhile True:\n    nou = [min(range(k), key=lambda j: (abs(x - c[j]), j)) for x in v]\n    if nou == grup:\n        break\n    grup = nou\n    it += 1\n    for j in range(k):\n        g = [v[i] for i in range(n) if grup[i] == j]\n        if g:\n            c[j] = sum(g) / len(g)\nprint(it)\nprint(*[f'{x:.2f}' for x in c])\nprint(*grup)",
          "7 2\n1 2 3 8 9 10 25\n1 9", "6 3\n1 2 10 11 20 21\n1 2 3", "4 2\n5 5 5 5\n0 10"),
        P("Suma pătratelor distanțelor (inerția)", "ușor", "Pe prima linie n și k, pe a doua n valori, pe a treia k centroizi. Atribuie fiecare valoare celui mai apropiat centroid și afișează suma pătratelor distanțelor (inerția) cu 2 zecimale. O inerție mai mică înseamnă grupuri mai compacte.",
          "n, k = map(int, input().split())\nv = list(map(float, input().split()))\nc = list(map(float, input().split()))\nprint(f'{sum(min((x - cj) ** 2 for cj in c) for x in v):.2f}')",
          "7 2\n1 2 3 8 9 10 25\n2 13", "7 2\n1 2 3 8 9 10 25\n5.5 25", "3 1\n1 2 3\n2"),
    ],
    quiz=[("K-means este un algoritm de:", ["clasificare supervizată", "clusterizare nesupervizată", "regresie", "sortare"], 1, "Nu folosește etichete."),
          ("Când se oprește K-means?", ["după exact 10 iterații", "când atribuirile nu se mai schimbă", "când un grup are un singur punct", "niciodată"], 1, "Sau la un număr maxim de iterații."),
          ("Ce devine un centroid după o iterație?", ["punctul cel mai îndepărtat", "media punctelor din grupul lui", "un punct aleator", "rămâne la fel"], 1, "De aici numele „means”.")],
))

LECTII.append(dict(
    id="n8", nr="8", scurt="Arbori de decizie", titlu="Arbori de decizie: entropie, Gini, câștig informațional",
    programa="Programa cap. 7: clasificare, arbore de decizie, algoritmul bazat pe arborele de decizie",
    obiective=["cum clasifică un arbore (întrebări de tip „atribut = valoare?”)", "entropia și indicele Gini ale unui nod", "alegerea atributului cu cel mai mare câștig informațional"],
    teorie=REG + """<p>Un arbore de decizie pune întrebări despre atribute; fiecare ramură duce la o altă întrebare sau la o frunză cu o clasă. La construire, în fiecare nod se alege atributul care separă cel mai bine clasele:</p>
<ul><li><b>Entropia</b> unui nod: H = −Σ pᵢ · log₂ pᵢ (0 = nod pur; 1 = jumătate–jumătate la două clase).</li><li><b>Gini</b>: G = 1 − Σ pᵢ².</li><li><b>Câștigul informațional</b> al unui atribut: H(părinte) − Σ (nᵥ / n) · H(copil v), suma fiind după valorile v ale atributului.</li></ul>
<p>Se alege atributul cu câștigul maxim și se continuă recursiv până la noduri pure sau o adâncime maximă (pre-tăiere, împotriva supraînvățării).</p>""" + CO('''import math
def H(etichete):
    n = len(etichete)
    return -sum(etichete.count(c) / n * math.log2(etichete.count(c) / n) for c in set(etichete))
y = ["da"] * 9 + ["nu"] * 5
print(round(H(y), 3))'''),
    exercitii=[
        P("Entropia și Gini", "ușor", "Pe o linie, etichetele de clasă ale exemplelor dintr-un nod. Afișează entropia și indicele Gini, cu 4 zecimale.",
          "import math\ny = input().split()\nn = len(y)\nfr = [y.count(c) / n for c in set(y)]\nprint(f'{-sum(p * math.log2(p) for p in fr) + 0.0:.4f} {1 - sum(p * p for p in fr):.4f}')",
          "da da da da da da da da da nu nu nu nu nu", "A A A A", "x y"),
        P("Cel mai bun atribut", "dificil", "Pe prima linie n și m (exemple, atribute), pe a doua numele celor m atribute, apoi n linii cu m valori categorice urmate de clasă. Afișează, pentru fiecare atribut, câștigul informațional (4 zecimale), apoi numele atributului cu câștig maxim (primul, la egalitate).",
          "import math\ndef H(y):\n    n = len(y)\n    return -sum(y.count(c) / n * math.log2(y.count(c) / n) for c in set(y)) + 0.0\nn, m = map(int, input().split())\nnume = input().split()\nX, y = [], []\nfor _ in range(n):\n    r = input().split()\n    X.append(r[:m]); y.append(r[m])\nh0 = H(y)\ncast = []\nfor j in range(m):\n    rest = 0\n    for v in set(r[j] for r in X):\n        yv = [y[i] for i in range(n) if X[i][j] == v]\n        rest += len(yv) / n * H(yv)\n    cast.append(h0 - rest)\n    print(nume[j], f'{h0 - rest:.4f}')\nprint(nume[cast.index(max(cast))])",
          "6 2\nvreme vant\nsoare slab da\nsoare puternic nu\nploaie slab nu\nploaie puternic nu\nsoare slab da\nnor slab da", "4 2\na b\nx p 1\nx q 1\ny p 0\ny q 0"),
    ],
    quiz=[("Ce entropie are un nod cu toate exemplele din aceeași clasă?", ["1", "0", "0,5", "infinit"], 1, "Nod pur."),
          ("Ce atribut se alege într-un nod?", ["primul din tabel", "cel cu câștigul informațional maxim", "cel cu cele mai multe valori", "unul aleator"], 1, "Separă cel mai bine clasele."),
          ("Cum se previne supraînvățarea unui arbore?", ["mai multe atribute", "limitarea adâncimii (pre-tăiere)", "date fără etichete", "entropie mai mare"], 1, "max_depth etc.")],
))

LECTII.append(dict(
    id="n9", nr="9", scurt="Perceptron și rețele neuronale", titlu="Perceptronul și principiul rețelelor neuronale",
    programa="Programa cap. 7: rețele neuronale, rețele perceptron, principiu de învățare prin rețeaua neuronală",
    obiective=["neuronul artificial: sumă ponderată + funcție de activare", "regula de învățare a perceptronului", "limita perceptronului (XOR) și ideea rețelelor multistrat"],
    teorie=REG + """<p>Perceptronul calculează s = w₁x₁ + … + wₙxₙ + b și dă ieșirea o = 1 dacă s &gt; 0, altfel 0. <b>Învățarea:</b> pentru fiecare exemplu (x, t), dacă o ≠ t: wᵢ ← wᵢ + η·(t − o)·xᵢ și b ← b + η·(t − o). Se parcurg exemplele în epoci, până la o epocă fără erori. Perceptronul învață doar probleme <b>liniar separabile</b> (AND, OR), nu și XOR. <b>Rețelele neuronale</b> pun neuroni în straturi (intrare – ascunse – ieșire), cu activări neliniare, și se antrenează prin propagarea înapoi a erorii (backpropagation) și coborâre pe gradient; ele stau la baza modelelor generative actuale.</p>""",
    exercitii=[
        P("Antrenarea perceptronului", "mediu", "Pe prima linie η și numărul maxim de epoci E, apoi 4 linii <code>x1 x2 t</code> (o funcție logică). Pornind de la w1 = w2 = b = 0, parcurge exemplele în ordine, epocă cu epocă, aplicând regula de învățare, până la o epocă fără erori sau E epoci. Afișează după fiecare epocă: numărul epocii, numărul de erori și w1 w2 b (valori cu o zecimală).",
          "eta, E = input().split()\neta, E = float(eta), int(E)\nD = [tuple(map(int, input().split())) for _ in range(4)]\nw1 = w2 = b = 0.0\nfor ep in range(1, E + 1):\n    err = 0\n    for x1, x2, t in D:\n        o = 1 if w1 * x1 + w2 * x2 + b > 0 else 0\n        if o != t:\n            err += 1\n            w1 += eta * (t - o) * x1\n            w2 += eta * (t - o) * x2\n            b += eta * (t - o)\n    print(ep, err, f'{w1:.1f} {w2:.1f} {b:.1f}')\n    if err == 0:\n        break",
          "1 10\n0 0 0\n0 1 0\n1 0 0\n1 1 1", "1 10\n0 0 0\n0 1 1\n1 0 1\n1 1 1", "1 5\n0 0 0\n0 1 1\n1 0 1\n1 1 0"),
        P("Ieșirea unui neuron", "ușor", "Pe prima linie ponderile w (n valori), pe a doua b, apoi intrările x (n valori). Afișează suma ponderată s (2 zecimale) și ieșirea perceptronului (1 dacă s &gt; 0, altfel 0).",
          "w = list(map(float, input().split()))\nb = float(input())\nx = list(map(float, input().split()))\ns = sum(w[i] * x[i] for i in range(len(w))) + b\nprint(f'{s:.2f}', 1 if s > 0 else 0)",
          "1 1\n-1.5\n1 1", "0.5 -2 1\n0.2\n1 1 1", "2\n0\n0"),
    ],
    quiz=[("Ce funcție logică NU poate învăța un singur perceptron?", ["AND", "OR", "XOR", "NOT"], 2, "Nu este liniar separabilă."),
          ("Când se modifică ponderile în regula perceptronului?", ["la fiecare exemplu", "doar când ieșirea este greșită", "doar la final", "niciodată"], 1, "t − o ≠ 0."),
          ("Rețelele multistrat se antrenează de regulă prin:", ["sortare", "backpropagation și coborâre pe gradient", "K-means", "backtracking"], 1, "Propagarea înapoi a erorii.")],
))

LECTII.append(dict(
    id="n10", nr="10", scurt="Evaluarea modelelor", titlu="Evaluarea modelelor: matricea de confuzie, precizie, recall, F1, validare încrucișată",
    programa="Programa cap. 7: testare, evaluare în rezolvarea problemelor de învățare automată",
    obiective=["TP, TN, FP, FN și matricea de confuzie", "acuratețe, precizie, recall, F1 – și când contează fiecare", "validarea încrucișată k-fold"],
    teorie=REG + T(["Metrică", "Formulă", "Când contează"], ["acuratețe", "(TP + TN) / total", "clase echilibrate"], ["precizie", "TP / (TP + FP)", "alarmele false costă (spam)"], ["recall (sensibilitate)", "TP / (TP + FN)", "nu ai voie să ratezi pozitivi (boală)"], ["F1", "2·P·R / (P + R)", "echilibru între precizie și recall"]) +
    """<p>La <b>clase dezechilibrate</b> acuratețea înșală: un „model” care spune mereu „negativ” are 90% acuratețe dacă 90% din date sunt negative. <b>Validarea încrucișată k-fold</b>: datele se împart în k părți; de k ori se antrenează pe k − 1 părți și se testează pe partea rămasă; se face media scorurilor.</p>""",
    exercitii=[
        P("Metricile clasificării", "mediu", "Pe prima linie n, pe a doua n etichete reale 0/1, pe a treia n etichete prezise 0/1 (clasa pozitivă este 1; există cel puțin o predicție 1 și cel puțin o etichetă reală 1). Afișează TP FP FN TN pe o linie, apoi acuratețea, precizia, recall-ul și F1, cu 3 zecimale.",
          "n = int(input())\nr = list(map(int, input().split()))\np = list(map(int, input().split()))\nTP = sum(1 for i in range(n) if r[i] == 1 and p[i] == 1)\nFP = sum(1 for i in range(n) if r[i] == 0 and p[i] == 1)\nFN = sum(1 for i in range(n) if r[i] == 1 and p[i] == 0)\nTN = n - TP - FP - FN\nP_ = TP / (TP + FP)\nR_ = TP / (TP + FN)\nF = 2 * P_ * R_ / (P_ + R_) if P_ + R_ else 0\nprint(TP, FP, FN, TN)\nprint(f'{(TP + TN) / n:.3f} {P_:.3f} {R_:.3f} {F:.3f}')",
          "10\n1 1 1 0 0 0 0 0 1 0\n1 0 1 1 0 0 0 0 1 0", "4\n1 0 1 0\n1 1 1 1", "3\n1 1 0\n0 1 0"),
        P("Împărțirea k-fold", "ușor", "Pe prima linie n și k (k divide n). Datele sunt indicii 0..n−1, împărțiți în k părți consecutive egale. Pentru fiecare pas i (de la 1), afișează pe o linie indicii de testare, apoi <code>|</code>, apoi indicii de antrenare.",
          "n, k = map(int, input().split())\nm = n // k\nfor i in range(k):\n    test = list(range(i * m, (i + 1) * m))\n    antr = [j for j in range(n) if j not in test]\n    print(*test, '|', *antr)",
          "6 3", "4 2", "5 5"),
    ],
    quiz=[("Recall-ul este important mai ales când:", ["alarmele false sunt scumpe", "nu ai voie să ratezi cazurile pozitive", "clasele sunt egale", "ai multe atribute"], 1, "TP / (TP + FN)."),
          ("Un model care prezice mereu clasa majoritară poate avea:", ["acuratețe mare, dar recall 0 pe clasa minoritară", "precizie maximă", "F1 maxim", "acuratețe 0"], 0, "Acuratețea înșală la clase dezechilibrate."),
          ("La validarea 5-fold, de câte ori se antrenează modelul?", ["1", "5", "4", "25"], 1, "O dată pentru fiecare parte de testare.")],
))

LECTII.append(dict(
    id="n11", nr="11", scurt="NumPy, Pandas, Matplotlib, scikit-learn", titlu="Bibliotecile Python pentru învățare automată",
    programa="Programa cap. 7: Matplotlib, Pandas, Scikit-learn, NumPy",
    obiective=["operațiile NumPy cerute de programă (liste de valori, matrice, sisteme)", "Pandas: tabele, statistici, corelații, grupare, frecvențe", "Matplotlib: tipurile de grafice", "scikit-learn: fit / predict / evaluare"],
    teorie="""<div class="note warn">Aceste biblioteci nu rulează în editorul paginii și nu sunt permise în programele de la proba scrisă (doar builtins, io, math), dar programa cere să le cunoști: pot apărea în prezentări sau în întrebări teoretice. Exemplele de mai jos au fost rulate; exersează-le în Thonny, VS Code sau Google Colab.</div>
<h3>NumPy</h3>""" + CO('''import numpy as np
a = np.array([1, 2, 3, 4])
print(a * 2, a.sum(), a.mean(), a.std())
M = np.array([[2, 1], [1, 3]])
print(M @ M)                          # produs de matrice
print(M.T)                            # transpusa
print(np.linalg.solve(M, [5, 10]))    # sistemul 2x + y = 5, x + 3y = 10''') + "<h3>Pandas</h3>" + CO('''import pandas as pd
df = pd.DataFrame({"clasa": ["9A", "9A", "9B", "9B", "9A"], "ore": [10, 4, 8, 2, 12], "nota": [10, 6, 9, 5, 10]})
print(df["nota"].mean(), df["nota"].std().round(3), df["nota"].min(), df["nota"].max())
print(df.groupby("clasa")["nota"].mean().round(2).to_dict())
print(df["clasa"].value_counts().to_dict())
print(round(df["ore"].corr(df["nota"]), 3))
q1, q3 = df["ore"].quantile([0.25, 0.75])
print(df[(df["ore"] >= q1 - 1.5 * (q3 - q1)) & (df["ore"] <= q3 + 1.5 * (q3 - q1))].shape)''') + """
<h3>Matplotlib</h3>""" + C('''import matplotlib.pyplot as plt
plt.plot(x, y)              # grafic liniar          plt.plot(x, y, "o")   # puncte
plt.scatter(x, y)           # diagramă de dispersie  plt.bar(categorii, valori)
plt.hist(valori, bins=5)    # histogramă              plt.boxplot(valori)   # box-plot
plt.xlabel("ore"); plt.ylabel("nota"); plt.title("Ore vs. notă"); plt.show()''') + "<h3>scikit-learn</h3>" + CO('''from sklearn.neighbors import KNeighborsClassifier
from sklearn.linear_model import LinearRegression
from sklearn.metrics import accuracy_score
X = [[1, 1], [2, 1], [3, 2], [4, 4], [5, 4], [4, 5]]
y = ["A", "A", "A", "B", "B", "B"]
knn = KNeighborsClassifier(n_neighbors=3).fit(X, y)       # antrenare
print(knn.predict([[4, 3]]), accuracy_score(y, knn.predict(X)))
reg = LinearRegression().fit([[1], [2], [3], [4], [5]], [2, 4, 5, 4, 5])
print(round(reg.coef_[0], 2), round(reg.intercept_, 2), reg.predict([[6]]).round(2))'''),
    quiz=[("Ce funcție NumPy rezolvă sistemul A·x = b?", ["np.dot", "np.linalg.solve", "np.solve", "np.inv"], 1, "np.linalg.solve(A, b)."),
          ("Ce metodă Pandas dă frecvența valorilor unice ale unei coloane?", ["describe()", "value_counts()", "unique_count()", "groupby()"], 1, "value_counts()."),
          ("Ce grafic Matplotlib arată mediana, quartilele și valorile extreme?", ["plt.bar", "plt.hist", "plt.boxplot", "plt.plot"], 2, "Box-plot."),
          ("În scikit-learn, antrenarea se face cu:", ["predict()", "fit()", "score()", "train()"], 1, "model.fit(X, y).")],
))
