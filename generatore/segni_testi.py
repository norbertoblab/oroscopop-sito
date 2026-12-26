"""Testi fissi delle pagine dei segni: nome con articolo, articolo con "di", elemento, qualità, pianeta, carattere, in amore."""
FISSI = {
"Ariete":("l'Ariete","dell'Ariete","fuoco","cardinale","Marte","Parte prima del via e arriva spesso prima degli altri. L'Ariete ha coraggio, franchezza e la pazienza di un semaforo giallo: se una cosa gli piace, l'ha già iniziata.","In amore si fa avanti senza giri di parole. Si annoia con chi risponde «vediamo» e si scioglie con chi gli tiene testa."),
"Toro":("il Toro","del Toro","terra","fisso","Venere","Ama le cose fatte bene, il cibo buono e le decisioni prese una volta sola. Il Toro è affidabile e concreto, ed è testardo solo quando ha ragione: cioè, dice lui, sempre.","In amore va piano e resta a lungo. Dimostra affetto con i gesti: una cena, una coperta, l'ultima fetta divisa a metà."),
"Gemelli":("i Gemelli","dei Gemelli","aria","mobile","Mercurio","Curiosi, veloci e con dodici schede aperte, anche nella testa. I Gemelli sanno parlare con chiunque e cambiano idea in corsa, spesso migliorandola.","In amore si comincia dalla conversazione. Conquista chi li fa ridere e chi non si offende se rispondono al terzo messaggio."),
"Cancro":("il Cancro","del Cancro","acqua","cardinale","Luna","Protegge, ricorda e cucina per otto anche quando siete in due. Il Cancro ha una corazza robusta e un interno morbidissimo, con un umore che segue la Luna.","In amore cerca casa, prima ancora che passione. Serve tempo per entrare, ma poi il posto a tavola è per sempre."),
"Leone":("il Leone","del Leone","fuoco","fisso","Sole","Generoso, teatrale e naturalmente al centro della foto. Il Leone scalda la stanza in cui entra e difende chi ama a voce alta, meglio se con pubblico.","In amore dà moltissimo e gradisce un complimento, anche due. L'indifferenza è l'unica cosa che non perdona."),
"Vergine":("la Vergine","della Vergine","terra","mobile","Mercurio","Nota il dettaglio che tutti hanno saltato e lo sistema senza farlo pesare. Quasi. La Vergine è precisa, utile e molto più ironica di quanto lasci credere.","In amore si prende cura: ti ricorda l'ombrello, la visita, la password. È il suo modo di dire «ti amo»."),
"Bilancia":("la Bilancia","della Bilancia","aria","cardinale","Venere","Cerca armonia, bellezza e un ristorante che vada bene a tutti. La Bilancia ha tatto e buon gusto, e impiega mezz'ora a scegliere perché vede davvero entrambi i lati.","In amore è romantica e diplomatica. Detesta le scenate, ma va aiutata a dire subito che cosa non va."),
"Scorpione":("lo Scorpione","dello Scorpione","acqua","fisso","Plutone, con Marte","Osserva, intuisce e tace, che è la parte più inquietante. Lo Scorpione vive tutto a volume alto anche quando sembra in silenzioso, e la sua lealtà non ha mezze misure.","In amore vuole la verità, tutta. Niente segreti piccoli: li ha già scoperti."),
"Sagittario":("il Sagittario","del Sagittario","fuoco","mobile","Giove","Ottimista di professione, con la valigia mezza pronta. Il Sagittario ama viaggiare, imparare e dire quello che pensa, di solito in quest'ordine.","In amore serve spazio e un po' di avventura. Chi prova a mettergli un guinzaglio resta con il guinzaglio in mano."),
"Capricorno":("il Capricorno","del Capricorno","terra","cardinale","Saturno","Sale con calma e arriva in cima mentre gli altri cercano le scarpe. Il Capricorno è serio, tenace e dotato di un umorismo così asciutto che molti se ne accorgono il giorno dopo.","In amore promette poco e mantiene tutto. Il romanticismo c'è: è scritto in agenda."),
"Acquario":("l'Acquario","dell'Acquario","aria","fisso","Urano, con Saturno","Vive qualche anno avanti e ogni tanto torna a riferire. L'Acquario è originale, indipendente e affezionato all'umanità intera, un po' meno alle telefonate.","In amore vuole prima un'amicizia, poi il resto. Lasciategli la sua libertà e tornerà da solo, con un'idea nuova."),
"Pesci":("i Pesci","dei Pesci","acqua","mobile","Nettuno, con Giove","Sentono tutto, anche quello che non hai detto. I Pesci sono creativi, empatici e ottimi ascoltatori, con un rapporto personale e fantasioso con gli orari.","In amore si danno senza riserve e sognano in grande. Hanno bisogno di qualcuno che sogni con loro e trovi le chiavi."),
}
# Stessa formula di base/js/app.js (funzione affinita): se cambia una, cambia l'altra.
BASE = [78, 58, 82, 52, 91, 55, 74]
def _caso(t, n):
    h = 2166136261
    for c in t: h = ((h ^ ord(c)) * 16777619) & 0xFFFFFFFF
    h ^= h >> 13
    return h % n
def affinita(a, b):
    N = list(FISSI); x, y = sorted((a, b), key=N.index); d = N.index(y) - N.index(x); d = min(d, 12 - d)
    return BASE[d] + _caso(x + y, 13) - 6
