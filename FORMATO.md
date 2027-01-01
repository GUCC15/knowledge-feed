# Formato dei post

Ogni post inizia con una riga `@`. Una scheda per riga, nell'ordine in cui si leggono. Il carattere `|` separa i campi, quindi non va usato nel testo.

```
@id-breve|Categoria|Nome breve|Titolo
Titolo di copertina che nomina il soggetto|Una riga che dice chi o cos'è
#1889|Titolo|Testo con un numero o una data in grande (max 11 caratteri)
Titolo|Testo semplice, massimo 340 caratteri
~Titolo|1960=Fatto;1964=Fatto;1967=Fatto
^Titolo|Prima cosa=testo;Seconda cosa=testo|Frase sotto il confronto
F:dato da ricordare;altro dato;altro dato
T:domanda che divide|tesi da una parte|tesi dall'altra
H:domanda difficile a cui rispondere a voce
Q:domanda|opzione|opzione|opzione|0
S:Nome della fonte|https://indirizzo
P:Voce di it.wikipedia di un luogo o oggetto,Altra voce
```

- Categorie: Politica, Storia d'Italia, Storia antica, Imprese, Personaggi, Curiosità, Economia, Scienza, Spazio, Animali, Crescita.
- Curiosità: 5 o 6 schede, `T` e `H` facoltativi. Le altre: 9-12 schede, tutta la storia dall'inizio.
- `Q`: l'ultimo numero è la posizione della risposta giusta (0, 1 o 2).
- `P`: da lì l'app prende le foto. Luoghi, oggetti, animali, monumenti; mai persone.

Pubblicare: `python3 pubblica.py bozza.txt`, poi commit e push su `main`.

## Foto: solo foto scelte a mano

`"foto": [[numero_scheda, {"src": "https://upload.wikimedia.org/…", "alt": "didascalia in italiano", "cr": "didascalia. Foto: autore, Wikimedia Commons, licenza"}]]`

Ogni foto deve mostrare proprio ciò di cui parla quella scheda (evento, luogo, oggetto, specie). La didascalia dice se è di oggi o dell'epoca. Se non esiste una foto adatta, non metterne: l'app mostra il disegno. Mai abbinarle in automatico e mai usare `ph`.
