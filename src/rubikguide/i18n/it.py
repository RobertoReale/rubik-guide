"""Testi in italiano."""

T = {
    'lang': 'it',
    'front': 'DAVANTI',
    'footer': 'Il Cubo di Rubik · Metodo a strati',
    'alg': 'algoritmo',
    'grey_note': 'In grigio i pezzi che in questo momento non contano.',

    # copertina
    'cover_tag': 'GUIDA PER PRINCIPIANTI',
    'title': 'Il Cubo di Rubik 3×3',
    'subtitle': 'Metodo a strati, passo dopo passo',
    'by': 'a cura di',
    'steps_title': 'I 7 passi',
    'steps': ['Croce bianca', 'Angoli bianchi (1° strato)', 'Spigoli del 2° strato', 'Croce gialla',
              'Spigoli gialli al posto giusto', 'Angoli gialli al posto giusto', 'Angoli gialli orientati'],
    'cover_note': 'Ogni algoritmo e ogni disegno di questa guida è stato generato e controllato con un simulatore del cubo '
                  '(vedi l\'ultima pagina). In fondo trovi anche cosa fare se il cubo non si risolve.',

    # 0 notazione
    'n_title': 'Come leggere la guida',
    'n_pieces_h': 'I pezzi',
    'n_pieces_1': 'Il cubo ha <b>6 centri</b>, <b>12 spigoli</b> (2 colori) e <b>8 angoli</b> (3 colori). I centri non si spostano mai: '
                  'il colore del centro <b>dice il colore della faccia</b>.',
    'n_pieces_2': 'Colori di questa guida: bianco opposto al giallo, verde opposto al blu, rosso opposto all\'arancione. '
                  'Se il tuo cubo ha altri colori, il metodo non cambia.',
    'n_hold_h': 'Come tenere il cubo',
    'n_hold': 'Dal passo 1 al passo 6: <b>bianco sotto, giallo sopra</b>. Al passo 7 il cubo si capovolge: <b>giallo sotto</b>. '
              'Gli strati si contano dal basso: 1° (bianco), 2° (centrale), 3° (giallo).',
    'anatomy': {'corner': 'angolo', 'edge': 'spigolo', 'center': 'centro'},
    'n_anatomy_cap': 'Una faccia vista di fronte',
    'n_iso_cap': 'Giallo sopra, verde davanti,<br>arancione a destra',
    'n_moves_h': 'Le mosse',
    'n_moves_1': 'Ogni lettera è una faccia: <b>R</b> destra, <b>L</b> sinistra, <b>U</b> sopra, <b>D</b> sotto, <b>F</b> davanti '
                 '(la faccia dietro, B, non serve). La lettera da sola è un quarto di giro in <b>senso orario guardando quella faccia '
                 'di fronte</b>; con l\'apice (<b>R′</b>) il giro è antiorario; con il <b>2</b> (<b>U2</b>) è mezzo giro, e il verso non conta.',
    'n_moves_2': 'Nei riquadri vedi sempre il cubo <b>da davanti</b>: la freccia mostra dove si spostano i quadratini davanti.',
    'n_LD_tip': '<b>Attenzione a L e D.</b> L è "orario guardando la faccia sinistra", quindi da davanti la colonna sinistra <b>scende</b>. '
                'D è "orario guardando sotto", quindi da davanti la riga in basso va <b>a destra</b>.',
    'n_afterR_cap': 'Cubo risolto dopo <b>R</b>:<br>la colonna destra è salita',
    'n_conv_h': 'Due convenzioni',
    'n_sexy': 'Si usa nei passi 2 e 7. Fatta 6 volte di fila riporta il cubo com\'era.',
    'n_topview': '<b>Vista dall\'alto</b>: nei disegni della faccia gialla il lato in basso è sempre <b>DAVANTI</b> (c\'è scritto sotto), '
                 'quello in alto è dietro. Le strisce intorno sono i colori sui lati.',
    'n_layer_vs_cube': '<b class="t">Girare uno strato ≠ girare tutto il cubo.</b> "Gira U" muove solo lo strato in alto. '
                       '"Gira tutto il cubo" vuol dire cambiare la faccia che hai davanti senza muovere nessuno strato: '
                       'i centri cambiano posto insieme a tutto il resto.',

    # 1 croce bianca
    's1_title': 'Croce bianca',
    's1_goal': 'Obiettivo: 4 spigoli bianchi intorno al centro bianco, ognuno con l\'altro colore uguale al centro della faccia laterale.',
    's1_a_h': 'a) La margherita',
    's1_a': 'Tieni il <b>giallo sopra</b>. Porta i 4 spigoli bianchi intorno al centro giallo, con il <b>bianco rivolto verso l\'alto</b>: '
            'sembrano i petali di un fiore. Non serve un algoritmo: sposta uno spigolo alla volta, girando prima lo strato U per non '
            'rovinare i petali già messi.',
    's1_daisy_cap': 'La margherita vista dall\'alto',
    's1_b_h': 'b) Da margherita a croce',
    's1_b': 'Tieni davanti una faccia che non ha ancora il suo spigolo bianco in basso. Gira <b>U</b> finché il petalo che si trova '
            '<b>davanti</b> ha il colore laterale uguale al centro davanti. Poi fai <b>F2</b>: lo spigolo scende sul fondo, con il bianco '
            'sotto. Gira tutto il cubo e ripeti con le altre facce.',
    's1_d0': 'Petalo davanti: colore<br>laterale ≠ centro',
    's1_d1': 'Ora il petalo davanti<br>coincide con il centro',
    's1_d2': 'Lo spigolo è al suo<br>posto sul fondo',
    's1_c_h': 'c) Risultato',
    's1_cross_cap': 'Il fondo visto da sotto<br>(lato davanti-destra)',
    's1_c': 'Croce bianca <b>sotto</b>, e ogni spigolo bianco ha l\'altro colore <b>uguale al centro</b> della sua faccia laterale. '
            'Se un solo colore non combacia la croce non è giusta: rifalla.',
    's1_tip': 'Se preferisci fare la croce in modo intuitivo con il bianco sopra, va bene: alla fine capovolgi il cubo, così il bianco va sotto.',

    # 2 angoli bianchi
    's2_title': 'Angoli bianchi (1° strato)',
    's2_goal': 'Obiettivo: completare la faccia bianca, con ogni angolo ai lati uguale ai centri.',
    's2_steps': '<b>1.</b> Cerca nello strato in alto un angolo con il bianco. <b>2.</b> Gira <b>U</b> finché l\'angolo è '
                '<b>esattamente sopra il suo posto</b>, cioè tra i due centri dei suoi altri due colori. <b>3.</b> Gira tutto il cubo per '
                'averlo <b>in alto davanti a destra</b>. <b>4.</b> Ripeti la Sexy Move finché l\'angolo è sceso al suo posto.',
    's2_count_h': 'Quante Sexy Move servono',
    'white_dir': {'R': 'bianco a <b>destra</b>', 'U': 'bianco <b>sopra</b>', 'F': 'bianco <b>davanti</b>'},
    's2_done_cap': 'Dopo: l\'angolo è al suo posto',
    's2_note': 'I contorni viola indicano l\'angolo da sistemare. In grigio i pezzi che in questo momento non contano. '
               'Il numero di Sexy Move dipende solo da dove guarda il bianco; puoi anche ripeterla finché vedi l\'angolo a posto.',
    's2_stuck': '<b class="t">Angolo incastrato.</b> Se un angolo bianco è già in basso ma nel posto sbagliato o girato male, '
                '<b>gira tutto il cubo</b> (non lo strato D, che rovinerebbe la croce) finché è in basso davanti a destra. Fai <b>una</b> '
                'Sexy Move: l\'angolo sale in alto e lo inserisci come sopra.',
    's2_s0': 'Angolo girato male<br>in basso a destra',
    's2_s1': 'Ora è in alto: inseriscilo<br>come nei casi sopra',

    # 3 secondo strato
    's3_title': 'Spigoli del 2° strato',
    's3_goal': 'Obiettivo: completare i primi due strati. Bianco sempre sotto.',
    's3_steps': '<b>1.</b> Cerca nello strato in alto uno spigolo <b>senza giallo</b>. <b>2.</b> Gira <b>U</b> finché il colore sul '
                '<b>lato</b> dello spigolo è uguale al centro sotto di lui, e tieni quella faccia davanti. <b>3.</b> Guarda il colore '
                '<b>sopra</b> lo spigolo: se è uguale al centro di destra usa l\'algoritmo <b>destro</b>, se è uguale al centro di '
                'sinistra usa il <b>sinistro</b>.',
    's3_right': 'Verso destra', 's3_left': 'Verso sinistra',
    's3_right_alg': 'algoritmo destro', 's3_left_alg': 'algoritmo sinistro',
    's3_r0': 'Lato = centro davanti,<br>sopra = centro destro',
    's3_l0': 'Lato = centro davanti,<br>sopra = centro sinistro',
    's3_done': 'Spigolo al suo posto',
    's3_stuck': '<b class="t">Spigolo incastrato.</b> Se in alto restano solo spigoli con il giallo ma uno spigolo del 2° strato è al '
                'posto sbagliato o girato, metti quel posto davanti a destra (o a sinistra) e fai l\'algoritmo destro (o sinistro) con '
                'uno spigolo giallo qualunque: lo spigolo incastrato sale in alto e poi lo inserisci normalmente.',

    # 4 croce gialla
    's4_title': 'Croce gialla',
    's4_goal': 'Obiettivo: 4 spigoli con il giallo verso l\'alto. Gli angoli per ora non contano (grigi nei disegni).',
    's4_alg': 'Si usa sempre lo stesso algoritmo:',
    's4_hold_h': 'Come tenere il cubo prima dell\'algoritmo',
    's4_dot': '<b>Punto</b><br>da qualsiasi lato',
    's4_L': '<b>L</b> dietro + sinistra<br>(le lancette alle 9:00)',
    's4_line': '<b>Linea orizzontale</b><br>da sinistra a destra',
    's4_cross': '<b>Croce</b>',
    's4_Lout': 'Dal punto la L esce <b>in un\'altra posizione</b> (qui davanti + destra). Prima di rifare l\'algoritmo gira U ({turn}) '
               'finché è dietro e a sinistra, come le lancette alle 9:00.',
    's4_vline': 'La linea deve essere <b>orizzontale</b>. Se è verticale, come qui, gira U di un quarto: con la linea verticale '
                'l\'algoritmo ti riporterebbe al punto.',
    's4_tip': 'In questo passo la riga in alto delle facce laterali può sembrare in disordine: è normale. I primi due strati non vengono toccati.',

    # 5 spigoli gialli
    's5_title': 'Spigoli gialli al posto giusto',
    's5_goal': 'Obiettivo: ogni spigolo giallo ha il colore laterale uguale al centro della sua faccia.',
    's5_steps': '<b>1.</b> Gira <b>U</b> finché almeno 2 spigoli sono allineati con i loro centri (si riesce sempre). <b>2.</b> Se sono '
                '<b>vicini</b>, gira <b>tutto il cubo</b> finché sono <b>dietro e a destra</b>. <b>3.</b> Fai l\'algoritmo: scambia lo '
                'spigolo davanti con quello a sinistra e lascia fermi gli altri due.',
    's5_e0': 'Giusti dietro e a destra (viola);<br>davanti e sinistra scambiati',
    's5_e1': 'Tutti e 4 allineati',
    's5_warn': '<b class="t">Non usare U per spostarli dietro e a destra.</b> Girando U i due spigoli non sarebbero più allineati con i '
               'loro centri. Per metterli dietro e a destra si gira tutto il cubo.',
    's5_opp_h': 'Caso degli spigoli opposti',
    's5_opp': 'Se gli unici due allineati sono <b>opposti</b> (davanti e dietro, oppure destra e sinistra), fai l\'algoritmo una volta da '
              'qualsiasi lato. Poi ricomincia dal punto 1: troverai due spigoli vicini.',
    's5_alg_then': 'algoritmo,<br>poi {u}',
    'rotate': {'y': 'gira tutto il cubo ¼ di giro (come U)', "y'": 'gira tutto il cubo ¼ di giro (come U′)', 'y2': 'gira tutto il cubo di ½ giro', '': ''},
    's5_o0': 'Allineati solo<br>davanti e dietro', 's5_o1': 'Ora due<br>vicini allineati', 's5_o2': 'Dietro e a destra', 's5_o3': 'Fatto',
    's5_grey': 'Gli angoli in grigio non contano ancora: l\'algoritmo li sposta, ed è normale.',

    # 6 posizione angoli
    's6_title': 'Angoli gialli al posto giusto',
    's6_goal': 'Obiettivo: ogni angolo nel suo posto, anche se girato male (l\'orientamento si sistema al passo 7).',
    's6_def': 'Un angolo è <b>al posto giusto</b> quando i suoi 3 colori sono gli stessi dei 3 centri che lo circondano, in qualsiasi ordine.',
    's6_steps': '<b>1.</b> Trova un angolo al posto giusto e <b>gira tutto il cubo</b> finché è <b>davanti a sinistra</b>. <b>2.</b> Fai '
                'l\'algoritmo: l\'angolo davanti a sinistra resta fermo e gli altri 3 ruotano tra loro, come indicano le frecce. '
                '<b>3.</b> Se non sono ancora tutti al posto, rifallo una seconda volta.',
    's6_c0': 'Davanti a sinistra (viola) è al posto giusto;<br>le frecce mostrano dove vanno gli altri 3',
    's6_c1': 'Tutti e 4 al posto giusto',
    's6_zero': '<b>Nessun angolo al posto giusto?</b><br>Fai l\'algoritmo una volta da qualsiasi lato: dopo almeno un angolo sarà al '
               'posto giusto. Poi riparti dal punto 1.',
    's6_never2': '<b>Mai esattamente 2.</b><br>Con gli spigoli già a posto non capita mai di avere solo 2 angoli giusti: o ce n\'è 1, '
                 'o nessuno, o sono tutti e 4. Se ne vedi 2, leggi la pagina "Se il cubo non si risolve".',

    # 7 orientamento
    's7_title': 'Angoli gialli orientati (ultimo passo)',
    's7_goal': 'Obiettivo: giallo verso il basso su tutti gli angoli, e il cubo è risolto.',
    's7_steps': '<b>1.</b> <b>Capovolgi il cubo</b>: giallo sotto, bianco sopra. Tieni la stessa faccia davanti e <b>non girare più tutto '
                'il cubo</b> fino alla fine. <b>2.</b> Muovi solo lo strato in basso (<b>D′</b>) finché in basso davanti a destra c\'è '
                'un angolo con il giallo <b>non</b> rivolto verso il basso. <b>3.</b> Ripeti la Sexy Move finché il giallo di '
                'quell\'angolo guarda in basso. <b>4.</b> Torna al punto 2 con il prossimo angolo. <b>5.</b> Alla fine gira D finché i '
                'lati sono allineati.',
    's7_cap': 'Esempio vero, calcolato dal simulatore: cubo visto da davanti-destra e <b>da sotto</b> (giallo in basso). '
              'Contorno viola = angolo in basso davanti a destra.',
    's7_warn_h': 'Avvisi importanti',
    's7_warn': ['Completa <b>sempre</b> la Sexy Move fino alla U′ finale, anche se il giallo è già sceso dopo la R′. Per ogni angolo '
                'servono 2 o 4 Sexy Move complete.',
                'A metà lavoro gli strati di sopra sembrano rovinati: <b>è normale</b>. Non girare tutto il cubo e non correggere nulla: '
                'tutto torna a posto con l\'ultimo angolo.',
                'Tra un angolo e l\'altro muovi <b>solo lo strato D</b>. Alla fine allinealo con D, D′ o D2.'],

    # problemi
    'tr_title': 'Se il cubo non si risolve',
    'tr_goal': 'Tre situazioni impossibili su un cubo regolare: se le vedi, il problema non è il metodo ma il cubo.',
    'tr_intro': 'Se un pezzo è stato girato a mano, è saltato fuori ed è stato rimesso male, o il cubo è stato smontato e rimontato a '
                'caso, il cubo può diventare <b>irrisolvibile</b>. Ecco come riconoscerlo (i casi sono stati verificati con il simulatore):',
    'tr_rows': [('Al passo 4 vedi 1 o 3 spigoli gialli sopra',
                 'La croce gialla non arriva mai, qualunque cosa fai: con un cubo regolare gli spigoli gialli sopra sono sempre 0, 2 o 4. '
                 'Causa: <b>uno spigolo capovolto</b>.'),
                ('Al passo 6 hai 2 angoli giusti, o sempre 0',
                 'Non riesci mai ad avere un solo angolo giusto, nemmeno ripetendo l\'algoritmo da lati diversi. '
                 'Causa: <b>due pezzi scambiati</b>.'),
                ('Al passo 7 il giallo è tutto sotto, ma sopra è in disordine',
                 'Gli strati di sopra non tornano a posto e nessun giro di D li sistema. Causa: <b>un angolo girato</b>.')],
    'tr_fix': '<b>Come rimediare.</b> Angolo girato: giralo a mano su se stesso nel verso giusto (su molti cubi si può fare). '
              'Spigolo capovolto: gira uno strato di 45°, fai leva delicatamente sullo spigolo, toglilo e rimettilo girato. '
              'Pezzi scambiati: smonta i due pezzi e scambiali. In tutti i casi la soluzione più sicura è smontare il cubo e '
              'rimontarlo già risolto.',
    'tr_other': '<b class="t">Prima di smontare,</b> controlla di aver tenuto il cubo come chiede il passo (bianco sotto fino al passo 6, '
                'giallo sotto al passo 7) e di aver distinto tra "gira U" e "gira tutto il cubo": quasi sempre l\'errore è lì.',

    # riepilogo
    'sum_title': 'Riepilogo degli algoritmi',
    'sum_head': ['Passo', 'Cosa', 'Algoritmo', 'Come tenere il cubo'],
    'sum_rows': [('2', 'Angoli bianchi', 'Angolo in alto davanti a destra, sopra il suo posto; bianco a destra 1, sopra 3, davanti 5 volte'),
                 ('3', 'Spigolo verso destra', 'Spigolo in alto davanti, lato = centro davanti, sopra = centro destro'),
                 ('3', 'Spigolo verso sinistra', 'Spigolo in alto davanti, lato = centro davanti, sopra = centro sinistro'),
                 ('4', 'Croce gialla', 'L dietro + sinistra; linea orizzontale; punto da qualsiasi lato'),
                 ('5', 'Spigoli gialli', 'Due spigoli giusti dietro e a destra (gira tutto il cubo)'),
                 ('6', 'Angoli gialli: posto', 'Angolo giusto davanti a sinistra (gira tutto il cubo)'),
                 ('7', 'Angoli gialli: orientamento', 'Giallo sotto; angolo in basso davanti a destra; poi solo D′')],
    'gold_h': 'Regole d\'oro',
    'gold': ['I centri non si muovono mai: sono loro a dire dove va ogni pezzo.',
             '"Gira U" e "gira tutto il cubo" sono cose diverse: leggi bene quale delle due chiede il passo.',
             'Se un algoritmo non funziona, quasi sempre il cubo era tenuto nella posizione sbagliata: ricontrolla la colonna "Come tenere il cubo".'],
    'ver_h': 'Come è stata verificata questa guida',
    'ver_intro': 'Un simulatore del cubo ha eseguito ogni mossa e ogni algoritmo. Il verso delle frecce e tutti i disegni dei cubi sono '
                 'generati dallo stato simulato, non disegnati a mano. Una seconda verifica, fatta con una libreria esterna (pycuber), '
                 'controlla ogni disegno di questo documento. Controlli superati ({n}):',
    'checks': {
        'arrows': 'Frecce delle mosse ricavate dal simulatore (R su, L giù, U sinistra, D destra, F orario)',
        'sexy6': 'La Sexy Move ripetuta 6 volte (e non prima) riporta il cubo com\'era',
        'daisy_petals': 'Margherita: i 4 spigoli bianchi stanno sopra con il bianco verso l\'alto',
        'daisy_random': 'Margherita → croce: {n} margherite casuali diventano una croce bianca giusta',
        'corner_counts': 'Angoli bianchi: bianco a destra 1, sopra 3, davanti 5 Sexy Move',
        'corner_counts_random': 'Angoli bianchi: confermato su {n} stati casuali',
        'corner_stuck': 'Angolo incastrato: una Sexy Move lo porta in alto davanti a destra ({n} casi)',
        'corner_stuck_example': 'Esempio di angolo incastrato valido',
        'edge_right_start': 'Spigolo verso destra: posizione di partenza come descritta',
        'edge_left_start': 'Spigolo verso sinistra: posizione di partenza come descritta',
        'edges_random': '2° strato: la procedura funziona su {n} stati casuali, anche con lo spigolo incastrato',
        'cross_dot': 'Croce gialla: dal punto esce una L davanti + destra',
        'cross_L': 'Croce gialla: L dietro + sinistra → linea orizzontale',
        'cross_line': 'Croce gialla: linea orizzontale → croce',
        'cross_vline': 'Croce gialla: linea verticale → si torna al punto',
        'cross_random': 'Croce gialla: confermato su {n} stati casuali, primi due strati intatti',
        'yedges_example': 'Spigoli gialli: esempio con dietro e destra giusti',
        'yedges_solves': 'Spigoli gialli: l\'algoritmo li sistema tutti',
        'yedges_opposite_example': 'Spigoli gialli: esempio del caso opposti risolto come descritto',
        'yedges_always2': 'Spigoli gialli: girando U se ne allineano sempre almeno 2 ({n} casi)',
        'yedges_fixed': 'Spigoli gialli: fermi dietro e destra, scambiati davanti e sinistra ({n} casi)',
        'yedges_random': 'Spigoli gialli: la procedura completa funziona su {n} stati casuali',
        'ycorners_example': 'Angoli gialli: esempio con solo davanti-sinistra giusto',
        'ycorners_solves': 'Angoli gialli: l\'algoritmo li mette tutti al posto',
        'ycorners_cycle': 'Angoli gialli: davanti-sinistra resta fermo, gli altri 3 girano come le frecce',
        'ycorners_never2': 'Angoli gialli: mai esattamente 2 al posto giusto ({n} casi)',
        'ycorners_random': 'Angoli gialli: la procedura completa funziona su {n} stati casuali',
        'flip_z2': 'Capovolgimento: giallo sotto, stessa faccia davanti',
        'orient_example': 'Orientamento: l\'esempio disegnato termina con il cubo risolto',
        'orient_random': 'Orientamento: {n} casi casuali risolti, sempre 2 o 4 Sexy Move per angolo',
        'imp_flip': 'Cubo impossibile: con uno spigolo capovolto gli spigoli gialli sopra sono sempre 1 o 3',
        'imp_flip_example': 'Esempio di spigolo capovolto (3 spigoli gialli sopra)',
        'imp_swap_example': 'Esempio di due angoli scambiati (2 al posto giusto)',
        'imp_swap': 'Cubo impossibile: con due pezzi scambiati gli angoli giusti sono sempre 0 o 2 ({n} casi)',
        'imp_twist': 'Cubo impossibile: con un angolo girato il passo 7 non rimette a posto gli strati di sopra',
    },
}
