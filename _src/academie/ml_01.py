from util import C, CO, T, P

LECTII = []

PREZ = """<div class="note"><b>Pentru Subiectul I („Prezentați algoritmul …”)</b>: descrierea pașilor (3 p) · exemplificarea pe date mici (3 p) · complexitatea (1 p) · enunțul unei probleme (1 p) · descrierea soluției (2 p) · implementarea Python fără biblioteci externe (5 p). Mai jos ai un model complet.</div>"""
REG = "<p class='hint'>La examen programele folosesc doar <code>builtins</code>, <code>io</code>, <code>math</code>: toate algoritmii de mai jos sunt scriși de la zero, fără NumPy sau scikit-learn (bibliotecile sunt în lecția 11).</p>"

LECTII.append(dict(
    id="n1", nr="1", scurt="Ce este învățarea automată", titlu="Ce este învățarea automată: date, modele, antrenare, testare",
    programa="Programa cap. 7: date, atribute, etichete, model, antrenare, testare, predicție; generalizare",
    obiective=["vocabularul de bază (instanță, atribut, etichetă, model, predicție)", "supervizat vs. nesupervizat; regresie vs. clasificare vs. clusterizare", "de ce împărțim datele în antrenare și testare; supraînvățarea"],
    teorie=REG + T(["Termen", "Înțeles", "Exemplu (elevi)"],
        ["instanță", "un rând din date", "un elev"], ["atribut (caracteristică)", "o coloană folosită ca intrare", "ore de studiu, absențe"],
        ["etichetă (țintă)", "ce vrem să prezicem", "nota (număr) sau „promovat/respins” (clasă)"], ["model", "funcția învățată din date", "nota ≈ 0,6 · ore + 2,2"],
        ["antrenare", "ajustarea parametrilor modelului pe date cunoscute", "calculul lui 0,6 și 2,2"], ["predicție", "aplicarea modelului pe date noi", "pentru 6 ore ⇒ 5,8"]) + """
<h3>Tipuri de învățare</h3>
<ul><li><b>Supervizată</b> – datele au etichete. <em>Regresie</em>: eticheta este un număr (nota, prețul). <em>Clasificare</em>: eticheta este o categorie (spam/nespam). Algoritmi: regresie liniară, regresie logistică, KNN, arbori de decizie, perceptron.</li>
<li><b>Nesupervizată</b> – fără etichete; se caută structuri. <em>Clusterizare</em>: K-means.</li></ul>
<h3>Antrenare, testare, generalizare</h3>
<p>Modelul se antrenează pe o parte din date (de ex. 70–80%) și se evaluează pe restul, pe care nu le-a „văzut”. Scopul este <b>generalizarea</b> – predicții bune pe date noi. <b>Supraînvățarea</b> (overfitting): model prea complex, foarte bun pe antrenare, slab pe testare. <b>Subînvățarea</b>: model prea simplu, slab peste tot.</p>
<p><b>Calitatea datelor</b> contează mai mult decât algoritmul: date lipsă, greșite, puține sau dezechilibrate produc modele slabe („garbage in, garbage out”).</p>""",
    exercitii=[
        P("Împărțirea datelor", "ușor", "Pe prima linie n și procentul p de date pentru antrenare (0 &lt; p &lt; 100), pe a doua n valori. Primele ⌊n · p / 100⌋ valori formează setul de antrenare, restul setul de testare. Afișează cele două seturi pe linii separate (setul vid: <code>-</code>).",
          "n, p = map(int, input().split())\nv = input().split()\nk = n * p // 100\nprint(*v[:k] if k else ['-'])\nprint(*v[k:] if k < n else ['-'])",
          "10 80\n1 2 3 4 5 6 7 8 9 10", "5 50\na b c d e", "3 10\nx y z"),
        P("Acuratețea unor predicții", "ușor", "Pe prima linie n, pe a doua n etichete reale, pe a treia n etichete prezise (cuvinte). Afișează acuratețea (procentul de predicții corecte) cu două zecimale, urmată de <code>%</code>.",
          "n = int(input())\nr = input().split()\np = input().split()\nk = sum(1 for i in range(n) if r[i] == p[i])\nprint(f'{100 * k / n:.2f}%')",
          "5\nda nu da da nu\nda da da nu nu", "3\na b c\na b c", "4\n1 1 1 1\n0 0 0 0"),
    ],
    quiz=[("Prezicerea prețului unei locuințe este o problemă de:", ["clasificare", "regresie", "clusterizare", "sortare"], 1, "Eticheta este un număr."),
          ("Gruparea clienților în categorii, fără etichete cunoscute, este:", ["învățare supervizată", "clusterizare (nesupervizată)", "regresie", "testare"], 1, "Fără etichete."),
          ("Un model are 99% acuratețe la antrenare și 60% la testare. Problema este:", ["subînvățarea", "supraînvățarea", "datele de testare", "nimic"], 1, "A memorat datele de antrenare."),
          ("De ce testăm pe date nefolosite la antrenare?", ["e mai rapid", "ca să estimăm cum se comportă modelul pe date noi", "așa cere Python", "ca să avem mai multe date"], 1, "Generalizarea.")],
))

LECTII.append(dict(
    id="n2", nr="2", scurt="Pregătirea datelor", titlu="Pregătirea datelor: date lipsă, normalizare, standardizare, codificare",
    programa="Programa cap. 7: date complete/lipsă, normalizare, scalare, augmentare, codificare, organizarea datelor",
    obiective=["completarea datelor lipsă cu media", "normalizarea min-max și standardizarea z", "codificarea one-hot a atributelor categorice", "de ce aceeași transformare se aplică pe antrenare și testare"],
    teorie=REG + T(["Transformare", "Formulă / idee", "Când"],
        ["completare cu media", "valoarea lipsă ← media valorilor existente", "puține valori lipsă, atribut numeric"],
        ["normalizare min-max", "x' = (x − min) / (max − min), în [0, 1]", "algoritmi bazați pe distanțe (KNN, K-means)"],
        ["standardizare (z)", "z = (x − medie) / σ, σ = √(Σ(x − medie)² / n)", "atribute cu ordine de mărime diferite"],
        ["codificare one-hot", "câte o coloană 0/1 pentru fiecare categorie", "atribute categorice fără ordine (oraș, clasă)"],
        ["augmentare", "exemple noi prin transformări (rotire, oglindire, zgomot)", "imagini, date puține"]) + CO('''v = [10, 20, 40, 50]
mn, mx = min(v), max(v)
print([(x - mn) / (mx - mn) for x in v])
m = sum(v) / len(v)
sigma = (sum((x - m) ** 2 for x in v) / len(v)) ** 0.5
print([round((x - m) / sigma, 3) for x in v])''') + """
<p><b>Atenție:</b> min, max, medie și σ se calculează pe datele de antrenare și se aplică <em>la fel</em> pe cele de testare.</p>""",
    exercitii=[
        P("Normalizare min-max", "ușor", "Pe o linie, cel puțin două numere reale, nu toate egale. Afișează valorile normalizate min-max, fiecare cu 4 zecimale.",
          "v = list(map(float, input().split()))\nmn, mx = min(v), max(v)\nprint(*[f'{(x - mn) / (mx - mn):.4f}' for x in v])",
          "10 20 40 50", "3 3 9", "-5 0 5 10 15"),
        P("Date lipsă", "ușor", "Pe o linie, valori numerice întregi sau <code>?</code> (valoare lipsă), cel puțin una cunoscută. Înlocuiește fiecare <code>?</code> cu media valorilor cunoscute (2 zecimale) și afișează lista: valorile cunoscute ca întregi, cele completate cu 2 zecimale.",
          "v = input().split()\nc = [int(x) for x in v if x != '?']\nm = sum(c) / len(c)\nprint(*[x if x != '?' else f'{m:.2f}' for x in v])",
          "8 ? 10 6 ?", "5", "? 1 2"),
        P("Standardizare", "mediu", "Pe o linie, numere reale, nu toate egale. Afișează valorile standardizate z = (x − medie) / σ, unde σ = √(Σ(x − medie)² / n), cu 3 zecimale.",
          "v = list(map(float, input().split()))\nm = sum(v) / len(v)\ns = (sum((x - m) ** 2 for x in v) / len(v)) ** 0.5\nprint(*[f'{(x - m) / s:.3f}' for x in v])",
          "10 20 40 50", "1 2", "2 4 4 4 5 5 7 9"),
        P("Codificare one-hot", "mediu", "Pe prima linie n, apoi n valori categorice (cuvinte), câte una pe linie. Categoriile, ordonate alfabetic, devin coloane. Afișează pe prima linie categoriile, apoi pentru fiecare valoare vectorul 0/1 corespunzător.",
          "n = int(input())\nv = [input().strip() for _ in range(n)]\ncat = sorted(set(v))\nprint(*cat)\nfor x in v:\n    print(*[1 if x == c else 0 for c in cat])",
          "4\nCluj\nIasi\nCluj\nArad", "1\nX"),
    ],
    quiz=[("În ce interval aduce datele normalizarea min-max?", ["[−1, 1]", "[0, 1]", "[0, 100]", "medie 0"], 1, "Minimul devine 0, maximul 1."),
          ("Atributul „oraș” (Cluj, Iași, Arad) se codifică de preferință:", ["1, 2, 3", "one-hot", "cu media", "nu se folosește"], 1, "1, 2, 3 ar sugera o ordine falsă."),
          ("De ce scalăm datele pentru KNN?", ["ca să ocupe mai puțină memorie", "ca atributele cu valori mari să nu domine distanța", "ca să fie numere întregi", "nu e necesar"], 1, "Distanța euclidiană este sensibilă la scară.")],
))

LECTII.append(dict(
    id="n3", nr="3", scurt="Cum învață un model", titlu="Cum învață un model: funcția de cost și coborârea pe gradient",
    programa="Programa cap. 7: model, antrenare (învățare), principiul învățării",
    obiective=["funcția de cost MSE (eroarea medie pătratică)", "ideea coborârii pe gradient: pași mici în direcția în care eroarea scade", "rata de învățare"],
    teorie=REG + """
<p>Pentru modelul ŷ = a·x + b, eroarea pe un exemplu este ŷ − y. <b>Funcția de cost</b> J(a, b) = (1/n) · Σ(a·xᵢ + b − yᵢ)² (MSE) măsoară cât de prost este modelul. „A învăța” înseamnă a găsi a și b care fac J minim.</p>
<p><b>Coborârea pe gradient</b> (gradient descent): pornim de la a = b = 0 și repetăm<br>
a ← a − α · (2/n) · Σ(a·xᵢ + b − yᵢ) · xᵢ<br>b ← b − α · (2/n) · Σ(a·xᵢ + b − yᵢ)<br>
unde α este <b>rata de învățare</b>. Derivatele arată în ce direcție crește eroarea; mergem invers. α prea mare – pașii „sar” peste minim; α prea mic – învățare foarte lentă.</p>""" + CO('''x = [1, 2, 3, 4, 5]
y = [2, 4, 5, 4, 5]
n = len(x)
a = b = 0.0
alfa = 0.05
for pas in range(1, 2001):
    da = sum((a * x[i] + b - y[i]) * x[i] for i in range(n)) * 2 / n
    db = sum((a * x[i] + b - y[i]) for i in range(n)) * 2 / n
    a, b = a - alfa * da, b - alfa * db
    if pas in (1, 10, 100, 2000):
        J = sum((a * x[i] + b - y[i]) ** 2 for i in range(n)) / n
        print(pas, round(a, 4), round(b, 4), round(J, 4))'''),
    exercitii=[
        P("Eroarea medie pătratică", "ușor", "Pe prima linie a și b (parametrii modelului ŷ = a·x + b), pe a doua valorile x, pe a treia valorile y. Afișează MSE cu 4 zecimale.",
          "a, b = map(float, input().split())\nx = list(map(float, input().split()))\ny = list(map(float, input().split()))\nn = len(x)\nprint(f'{sum((a * x[i] + b - y[i]) ** 2 for i in range(n)) / n:.4f}')",
          "0.6 2.2\n1 2 3 4 5\n2 4 5 4 5", "1 0\n1 2 3\n1 2 3", "0 0\n1 2\n3 4"),
        P("Pași de coborâre pe gradient", "mediu", "Pe prima linie α și k, pe a doua valorile x, pe a treia y. Pornind de la a = b = 0, aplică k pași de coborâre pe gradient (formulele din teorie, actualizare simultană) și afișează a și b cu 4 zecimale.",
          "alfa, k = input().split()\nalfa, k = float(alfa), int(k)\nx = list(map(float, input().split()))\ny = list(map(float, input().split()))\nn = len(x)\na = b = 0.0\nfor _ in range(k):\n    da = sum((a * x[i] + b - y[i]) * x[i] for i in range(n)) * 2 / n\n    db = sum((a * x[i] + b - y[i]) for i in range(n)) * 2 / n\n    a, b = a - alfa * da, b - alfa * db\nprint(f'{a:.4f} {b:.4f}')",
          "0.05 1\n1 2 3 4 5\n2 4 5 4 5", "0.05 2000\n1 2 3 4 5\n2 4 5 4 5", "0.01 500\n0 1 2\n1 3 5"),
    ],
    quiz=[("Ce măsoară funcția de cost?", ["viteza algoritmului", "cât de mult greșește modelul pe date", "numărul de date", "memoria"], 1, "O valoare mică = model bun."),
          ("Ce se întâmplă dacă rata de învățare este prea mare?", ["învățare foarte lentă", "pașii pot sări peste minim, eroarea poate crește", "nimic", "modelul devine perfect"], 1, "Oscilații sau divergență."),
          ("În coborârea pe gradient, parametrii se modifică în direcția:", ["în care eroarea crește", "opusă gradientului (eroarea scade)", "aleatoare", "constantă"], 1, "Minus gradientul.")],
))

LECTII.append(dict(
    id="n4", nr="4", scurt="Regresia liniară", titlu="Regresia liniară (metoda celor mai mici pătrate)",
    programa="Programa cap. 7: învățare supervizată, regresie, algoritmul de regresie liniară",
    obiective=["formulele închise pentru a și b", "evaluarea cu MSE și R²", "prezentarea algoritmului ca la Subiectul I"],
    teorie=REG + """<p>Dreapta ŷ = a·x + b care minimizează suma pătratelor erorilor are:<br><b>a = Σ(xᵢ − x̄)(yᵢ − ȳ) / Σ(xᵢ − x̄)²</b>, &nbsp; <b>b = ȳ − a · x̄</b>.<br>Coeficientul de determinare <b>R² = 1 − Σ(yᵢ − ŷᵢ)² / Σ(yᵢ − ȳ)²</b> arată ce parte din variația lui y explică modelul (1 = perfect).</p>
<p><b>Regresia liniară multiplă</b>: ŷ = a₁x₁ + a₂x₂ + … + b; parametrii se obțin prin coborâre pe gradient sau rezolvând un sistem liniar (în practică, cu NumPy).</p>""" + PREZ + """
<h3>Model de prezentare</h3><p><b>Descriere:</b> se calculează mediile x̄ și ȳ; se parcurg datele o dată, acumulând Σ(xᵢ − x̄)(yᵢ − ȳ) și Σ(xᵢ − x̄)²; panta a este raportul lor, iar b = ȳ − a·x̄; predicția pentru un x nou este a·x + b. <b>Exemplificare:</b> (1, 2), (2, 4), (3, 5), (4, 4), (5, 5): x̄ = 3, ȳ = 4; abaterile x: −2, −1, 0, 1, 2; y: −2, 0, 1, 0, 1; Σ produse = 6; Σ pătrate = 10 ⇒ a = 0,6; b = 4 − 1,8 = 2,2; pentru x = 6: 5,8. <b>Complexitate:</b> O(n) timp, O(1) memorie suplimentară (două parcurgeri). <b>Aplicație:</b> estimarea notei din numărul de ore de studiu.</p>""",
    titlu_rezolvate="Aplicația, implementată", rezolvate=[dict(titlu="Nota estimată din orele de studiu", enunt="Se citesc n perechi (ore, notă) și un număr de ore h; afișează dreapta de regresie și nota estimată pentru h.",
        cod="n = int(input())\nx, y = [], []\nfor _ in range(n):\n    a, b = map(float, input().split())\n    x.append(a)\n    y.append(b)\nh = float(input())\nmx, my = sum(x) / n, sum(y) / n\nsxy = sum((x[i] - mx) * (y[i] - my) for i in range(n))\nsxx = sum((x[i] - mx) ** 2 for i in range(n))\na = sxy / sxx\nb = my - a * mx\nprint(f'y = {a:.2f}x + {b:.2f}')\nprint(f'{a * h + b:.2f}')", intrare="5\n1 2\n2 4\n3 5\n4 4\n5 5\n6")],
    exercitii=[
        P("Dreapta de regresie", "mediu", "Pe prima linie n (n ≥ 2), apoi n perechi <code>x y</code> (x nu sunt toate egale), apoi un x nou. Afișează a, b și predicția pentru x nou, fiecare cu 4 zecimale, pe o linie.",
          "n = int(input())\nx, y = [], []\nfor _ in range(n):\n    p, q = map(float, input().split())\n    x.append(p); y.append(q)\nh = float(input())\nmx, my = sum(x) / n, sum(y) / n\na = sum((x[i] - mx) * (y[i] - my) for i in range(n)) / sum((x[i] - mx) ** 2 for i in range(n))\nb = my - a * mx\nprint(f'{a:.4f} {b:.4f} {a * h + b:.4f}')",
          "5\n1 2\n2 4\n3 5\n4 4\n5 5\n6", "2\n0 1\n2 5\n10", "4\n1 10\n2 8\n3 6\n4 4\n0"),
        P("Coeficientul R²", "mediu", "Aceleași date (fără x nou la final). Afișează R² cu 4 zecimale (valorile y nu sunt toate egale).",
          "n = int(input())\nx, y = [], []\nfor _ in range(n):\n    p, q = map(float, input().split())\n    x.append(p); y.append(q)\nmx, my = sum(x) / n, sum(y) / n\na = sum((x[i] - mx) * (y[i] - my) for i in range(n)) / sum((x[i] - mx) ** 2 for i in range(n))\nb = my - a * mx\nss_res = sum((y[i] - (a * x[i] + b)) ** 2 for i in range(n))\nss_tot = sum((y[i] - my) ** 2 for i in range(n))\nprint(f'{1 - ss_res / ss_tot:.4f}')",
          "5\n1 2\n2 4\n3 5\n4 4\n5 5", "3\n1 2\n2 4\n3 6", "4\n1 3\n2 1\n3 4\n4 2"),
        dict(tip="aplicatie", titlu="Scrie prezentarea regresiei liniare", enunt="<p>Prezentați algoritmul de regresie liniară simplă, cu exemplificare pe datele (1, 3), (2, 5), (3, 7), (4, 9), complexitate și o aplicație (enunț, soluție, implementare).</p>",
             model="<p>x̄ = 2,5; ȳ = 6; abaterile x: −1,5, −0,5, 0,5, 1,5; y: −3, −1, 1, 3; Σ produse = 4,5 + 0,5 + 0,5 + 4,5 = 10; Σ pătrate = 5 ⇒ a = 2; b = 6 − 5 = 1 ⇒ y = 2x + 1 (datele sunt perfect liniare, R² = 1). Restul – ca în modelul din teorie.</p>",
             criterii=["formulele lui a și b", "calculele pe datele date, pas cu pas", "complexitatea O(n)", "o aplicație cu enunț, descriere și cod"]),
    ],
    quiz=[("Ce înseamnă R² = 1?", ["modelul nu explică nimic", "modelul explică perfect variația datelor", "eroare maximă", "date lipsă"], 1, "Toate punctele sunt pe dreaptă."),
          ("Panta dreptei de regresie se calculează cu:", ["Σ(x − x̄)(y − ȳ) / Σ(x − x̄)²", "ȳ − x̄", "max(y) / max(x)", "Σy / Σx"], 0, "Metoda celor mai mici pătrate."),
          ("Regresia liniară este învățare:", ["nesupervizată", "supervizată, de tip regresie", "supervizată, de tip clasificare", "prin întărire"], 1, "Eticheta este numerică.")],
))

LECTII.append(dict(
    id="n5", nr="5", scurt="Regresia logistică", titlu="Regresia logistică (clasificare binară)",
    programa="Programa cap. 7: clasificare, învățare supervizată",
    obiective=["funcția sigmoid și interpretarea ca probabilitate", "pragul de decizie 0,5", "funcția de cost log-loss și un pas de învățare"],
    teorie=REG + """<p>Pentru clasificare în două clase (0/1) se calculează z = w·x + b și probabilitatea <b>p = σ(z) = 1 / (1 + e<sup>−z</sup>)</b>, un număr între 0 și 1. Predicția: clasa 1 dacă p ≥ 0,5 (echivalent z ≥ 0), altfel 0. Costul folosit este <b>log-loss</b>: J = −(1/n)·Σ[yᵢ·ln pᵢ + (1 − yᵢ)·ln(1 − pᵢ)]; gradientul are forma simplă (pᵢ − yᵢ)·xᵢ, deci învățarea se face ca la regresia liniară: w ← w − α·(1/n)·Σ(pᵢ − yᵢ)·xᵢ, b ← b − α·(1/n)·Σ(pᵢ − yᵢ).</p>""" + CO('''import math
def sigmoid(z):
    return 1 / (1 + math.exp(-z))
w, b = 1.5, -6.0                    # model: promovat dacă 1,5·ore − 6 ≥ 0
for ore in [2, 4, 5, 8]:
    p = sigmoid(w * ore + b)
    print(ore, round(p, 3), 1 if p >= 0.5 else 0)'''),
    exercitii=[
        P("Predicții cu sigmoid", "ușor", "Pe prima linie w și b, pe a doua valori x. Pentru fiecare x afișează probabilitatea σ(w·x + b) cu 4 zecimale și clasa (1 dacă probabilitatea ≥ 0,5), separate prin spațiu, câte o pereche pe linie.",
          "import math\nw, b = map(float, input().split())\nfor x in map(float, input().split()):\n    p = 1 / (1 + math.exp(-(w * x + b)))\n    print(f'{p:.4f}', 1 if p >= 0.5 else 0)",
          "1.5 -6\n2 4 5 8", "0 0\n7", "-2 1\n0 1 0.5"),
        P("Log-loss", "mediu", "Pe prima linie n, pe a doua n etichete reale 0/1, pe a treia n probabilități prezise (strict între 0 și 1). Afișează log-loss cu 4 zecimale.",
          "import math\nn = int(input())\ny = list(map(int, input().split()))\np = list(map(float, input().split()))\nJ = -sum(y[i] * math.log(p[i]) + (1 - y[i]) * math.log(1 - p[i]) for i in range(n)) / n\nprint(f'{J:.4f}')",
          "4\n1 0 1 0\n0.9 0.2 0.6 0.4", "1\n1\n0.5", "2\n0 1\n0.99 0.01"),
        P("Antrenarea regresiei logistice", "dificil", "Pe prima linie α și k, pe a doua valorile x, pe a treia etichetele 0/1. Pornind de la w = b = 0, aplică k pași de coborâre pe gradient (formulele din teorie, actualizare simultană) și afișează w, b cu 4 zecimale, apoi clasele prezise pentru valorile x.",
          "import math\nalfa, k = input().split()\nalfa, k = float(alfa), int(k)\nx = list(map(float, input().split()))\ny = list(map(int, input().split()))\nn = len(x)\nw = b = 0.0\nfor _ in range(k):\n    p = [1 / (1 + math.exp(-(w * x[i] + b))) for i in range(n)]\n    dw = sum((p[i] - y[i]) * x[i] for i in range(n)) / n\n    db = sum(p[i] - y[i] for i in range(n)) / n\n    w, b = w - alfa * dw, b - alfa * db\nprint(f'{w:.4f} {b:.4f}')\nprint(*[1 if w * xi + b >= 0 else 0 for xi in x])",
          "0.5 1000\n1 2 3 6 7 8\n0 0 0 1 1 1", "0.1 1\n1 2\n0 1", "0.5 500\n2 4 5 8\n0 0 1 1"),
    ],
    quiz=[("Ce valori întoarce funcția sigmoid?", ["orice număr real", "numere între 0 și 1", "doar 0 sau 1", "numere negative"], 1, "Se interpretează ca probabilitate."),
          ("Pentru prag 0,5, clasa prezisă este 1 exact când:", ["z ≥ 0", "z ≤ 0", "z = 1", "p = 1"], 0, "σ(0) = 0,5."),
          ("Regresia logistică rezolvă probleme de:", ["regresie numerică", "clasificare", "clusterizare", "sortare"], 1, "În ciuda numelui.")],
))
