# Cubo di Rubik: una guida verificata al metodo a strati

*[English version](README.en.md)*

Una guida per principianti al cubo di Rubik 3×3 (metodo a strati) in **italiano** e **inglese**. I disegni non sono fatti a mano: li calcola un simulatore del cubo scritto in Python, e ogni frase della guida che descrive un fatto ("bianco a destra: 1 Sexy Move", "l'algoritmo tiene fermo l'angolo davanti a sinistra"…) è un test automatico.

📄 **PDF pronti:** [`output/Cubo di Rubik - Metodo a strati - Roberto Reale.pdf`](output/) · [`output/Rubiks Cube - Layer by layer method - Roberto Reale.pdf`](output/)

![Anteprima della guida](docs/img/anteprima-it.png)

---

## Da dove è nato

Qualche tempo fa avevo scritto a mano i miei appunti sul metodo a strati ([`docs/appunti-originali.pdf`](docs/appunti-originali.pdf)). Quando li ho riletti con calma ho trovato degli errori, e alcuni erano proprio di quelli che bloccano chi segue la guida:

| Pagina degli appunti | Errore | Correzione |
|---|---|---|
| 2 | Sexy Move scritta `R U R' U` | `R U R' U'` |
| 8 | L'angolo "giusto" è disegnato **dietro** a sinistra | L'algoritmo `R U' L' U R' U' L U` tiene fermo l'angolo **davanti** a sinistra |
| 8 | Il disegno del risultato sembra uno scambio di due angoli | Gli altri **tre** angoli ruotano tra loro |
| 7 e 9 | "Mettili dietro e a destra" / "davanti a sinistra" | Si gira **tutto il cubo**, non lo strato U: con U i pezzi non sarebbero più allineati ai centri |

Il problema di fondo era che sia i disegni sia il testo erano fatti a mano, e quindi nulla li controllava. Così ho deciso di rifare la guida come un piccolo progetto software:

1. un **modello del cubo** che esegue le mosse;
2. ogni **disegno generato** dallo stato del modello;
3. ogni **affermazione** della guida trasformata in un controllo eseguito su centinaia di cubi casuali;
4. una **verifica indipendente** con una libreria esterna, per non far controllare il codice solo da se stesso.

---

## Come funziona, passo per passo

### 1. Il modello del cubo (`src/rubikguide/cube.py`)

Ho scelto di non modellare i "cubetti" ma i **54 adesivi**. Ogni adesivo è identificato da:

- la posizione del cubetto, `p = (x, y, z)` con coordinate in `{-1, 0, 1}` (x verso destra, y verso l'alto, z verso chi guarda);
- la normale della faccia su cui sta, `n`, per esempio `(0, 0, 1)` per la faccia davanti.

Lo stato del cubo è una tupla di 54 lettere (`U`, `D`, `F`, `B`, `R`, `L`): il colore di ogni adesivo, chiamato come la faccia a cui appartiene nel cubo risolto.

Una mossa è una **rotazione di 90°** degli adesivi di uno strato. Per `R` prendo gli adesivi con `x = 1` e applico la matrice di rotazione intorno all'asse x sia alla posizione che alla normale:

```
p' = M·p      n' = M·n
```

"Orario guardando la faccia" significa rotazione negativa intorno alla normale uscente: `R` è −90° attorno a +x, `L` è −90° attorno a −x (cioè +90° attorno a +x), e così via. Le rotazioni di tutto il cubo (`x`, `y`, `z`) sono la stessa cosa applicata a tutti gli adesivi.

Per non ricalcolare le matrici ogni volta, all'avvio ogni mossa viene convertita una volta sola in una **permutazione** di 54 indici: applicare una mossa diventa `nuovo[i] = vecchio[perm[i]]`. `R'` è `R` ripetuta 3 volte, `R2` due volte.

### 2. Le frecce si ricavano dal modello

Le frecce dei riquadri delle mosse (R su, L giù, U a sinistra…) non le ho scritte io: `arrow_direction()` applica la mossa a un cubo con gli adesivi numerati e guarda dove finisce un adesivo della faccia davanti. Così è impossibile disegnare una freccia nel verso sbagliato, che era proprio uno dei rischi dei disegni a mano.

### 3. Le procedure della guida diventano codice (`src/rubikguide/examples.py`)

Ogni passo della guida è scritto due volte: una in italiano per chi legge e una in Python, **seguendo alla lettera il testo**. Per esempio, il passo 5 nel codice fa esattamente quello che dice la guida: gira U finché due spigoli vicini sono allineati, gira tutto il cubo finché sono dietro e a destra, poi esegue l'algoritmo.

Per i controlli genero cubi casuali con i primi due strati risolti (combinazioni casuali di algoritmi che toccano solo l'ultimo strato) e verifico che la procedura arrivi sempre in fondo. I controlli sono 35, per esempio:

- con il bianco a destra/sopra/davanti servono esattamente 1/3/5 Sexy Move;
- per la croce gialla: punto → L davanti-destra; L dietro-sinistra → linea orizzontale; linea orizzontale → croce; linea verticale → di nuovo punto;
- `R U R' U R U2 R' U` lascia fermi gli spigoli dietro e destra e scambia davanti e sinistra;
- con gli spigoli a posto, gli angoli al posto giusto sono sempre 0, 1 o 4 (mai 2);
- nell'ultimo passo ogni angolo richiede 2 o 4 Sexy Move.

Se un controllo fallisce, `build()` solleva un'eccezione e il PDF **non viene generato**.

Durante questo lavoro il codice mi ha fatto trovare anche un'ambiguità che nemmeno rileggendo avevo notato: nella "margherita" avevo scritto "prendi il petalo davanti e gira U finché combacia", ma girando U quel petalo si sposta. La frase corretta, verificata, è "gira U finché **il petalo che si trova davanti** ha il colore uguale al centro".

### 4. Gli stati di esempio

Ogni disegno "prima → algoritmo → dopo" parte da uno stato reale. Il modo più semplice per costruirlo è **andare all'indietro**: parto dal cubo risolto e applico l'**inverso** dell'algoritmo. Così so per certo che l'algoritmo riporta al risultato disegnato.

Per il caso degli "spigoli opposti" serviva uno stato con una proprietà precisa (solo davanti e dietro allineati, e nessun giro di U che dia due spigoli vicini): lo trovo con una **ricerca in ampiezza (BFS)** sugli stati raggiungibili con `U`, `U'` e l'algoritmo degli spigoli.

### 5. I disegni SVG (`src/rubikguide/svg.py`)

- **Vista 3D:** proiezione ortografica. Dalla direzione di vista `v` calcolo due vettori dello schermo (`destra = asse_y × v`, `su = v × destra`) e proietto il centro e i vertici di ogni adesivo visibile (quelli con `n·v > 0`). Con lo stesso codice ottengo il cubo visto da sopra-destra, da sopra-sinistra o **da sotto** (per l'ultimo passo, quando il giallo è in basso).
- **Vista dall'alto:** la faccia gialla con delle strisce che mostrano i colori laterali. Convenzione fissa: il lato in basso del disegno è sempre DAVANTI.
- I pezzi che in quel passo non contano sono disegnati in grigio, e il pezzo di cui si parla ha un contorno viola.

Ogni disegno ha un attributo `data-fig` con un nome, così i test possono ritrovarlo nel documento finale.

### 6. Impaginazione e PDF (`layout.py`, `i18n/`, `pdf.py`)

Le pagine sono HTML con CSS per la stampa A4 (`@page`, una pagina per passo). Tutti i testi stanno in `i18n/it.py` e `i18n/en.py`: le due versioni hanno esattamente gli stessi disegni, cambia solo il testo. Il PDF lo crea Chrome/Chromium in modalità headless; poi `pypdf` sostituisce i metadati del browser (date, programma di creazione) con solo titolo e autore.

### 7. Verifica indipendente (`tests/`)

Un modello che controlla solo se stesso potrebbe avere un errore di convenzione ovunque, e nessuno se ne accorgerebbe. Per questo i test usano **[pycuber](https://github.com/adrianliaw/PyCuber)**, una libreria esterna:

- `test_cube.py`: 500 sequenze casuali di mosse (comprese le rotazioni x, y, z) danno lo stesso cubo, adesivo per adesivo, nel mio modello e in pycuber;
- `test_drawings.py`: genera la guida, **legge ogni disegno dall'HTML** (colore di ogni adesivo, ricavato dalle coordinate dei poligoni) e lo confronta con lo stato calcolato da pycuber. Per ogni sequenza "prima → mosse → dopo" applica con pycuber le mosse scritte sulla freccia e controlla che il disegno successivo corrisponda. Controlla anche le frecce dei riquadri e quelle del ciclo degli angoli;
- `test_guide_claims.py`: esegue tutti i 35 controlli e verifica che ognuno abbia il suo testo in entrambe le lingue.

Ho anche controllato che i test non passino "a vuoto": cambiando il colore di **un solo** adesivo in un disegno, o il verso di una freccia, i test falliscono.

### 8. Cubi impossibili (pagina "Se il cubo non si risolve")

Confrontando la mia guida con altre guide online mancava una cosa: cosa fare quando il cubo è stato smontato e rimontato male. Qui entra in gioco un po' di teoria dei gruppi. Con le sole mosse legali:

- il numero di spigoli capovolti è sempre **pari**;
- la somma delle torsioni degli angoli è un multiplo di **3**;
- la permutazione dei pezzi è sempre **pari** (non si possono scambiare solo due pezzi).

Ho creato questi stati impossibili modificando direttamente gli adesivi (`flip_edge`, `twist_corner`, `swap_pieces`) e ho fatto eseguire al simulatore la guida, per vedere **dove** si blocca. Così la pagina può dire al lettore cosa vedrà:

| Problema | Sintomo |
|---|---|
| uno spigolo capovolto | al passo 4 restano 1 o 3 spigoli gialli sopra, la croce non arriva mai |
| due pezzi scambiati | al passo 6 gli angoli giusti sono sempre 0 o 2, mai 1 |
| un angolo girato | al passo 7 il giallo è tutto sotto, ma gli strati di sopra restano in disordine |

---

## Come si usa

Serve Python 3.10+ e, per il PDF, Google Chrome o Chromium.

```bash
pip install -r requirements-dev.txt

# genera le due guide (HTML + PDF) nella cartella output/
PYTHONPATH=src python -m rubikguide

# solo una lingua, con un altro nome (e una data, facoltativa) in copertina
PYTHONPATH=src python -m rubikguide --lang en --author "Mario Rossi" --date "2026"

# test
python -m pytest -q
```

Con `make`: `make install`, `make pdf`, `make test`. Se Chrome non viene trovato, si può indicare il percorso con la variabile d'ambiente `CHROME`.

## Struttura

```
src/rubikguide/
  cube.py        modello a 54 adesivi, mosse, rotazioni, query sullo stato
  examples.py    procedure della guida in codice, stati di esempio, 35 controlli
  svg.py         disegni: vista 3D, vista dall'alto, riquadri delle mosse
  layout.py      pagine HTML A4
  i18n/it.py     testi in italiano
  i18n/en.py     testi in inglese
  pdf.py         HTML -> PDF con Chrome headless
  __main__.py    riga di comando
tests/           verifica indipendente con pycuber
docs/            appunti originali e immagini
output/          PDF generati
```

## Numeri

- 11 pagine per lingua, ~100 disegni generati
- 35 controlli interni, ciascuno su centinaia di cubi casuali
- 24 test con pycuber (i test dei disegni girano su entrambe le lingue); un test controlla che nessun disegno resti senza verifica
- Generazione completa: pochi secondi

## Idee per il futuro

- versione interattiva nel browser (gli stessi SVG, animati mossa per mossa);
- un secondo metodo (CFOP a 4 passi per l'ultimo strato) usando lo stesso motore;
- schemi di colori personalizzabili.

## Licenza

Codice e guida sono rilasciati con licenza MIT (vedi [`LICENSE`](LICENSE)).
Rubik's Cube® è un marchio registrato di Spin Master Toys UK Limited; questo progetto non è affiliato al marchio.
