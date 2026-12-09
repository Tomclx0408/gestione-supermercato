# PA03 - Gestione ticket
from datetime import datetime
from gestione_utenti import verifica


class Ticket:
    def __init__(self, idTicket, utente, tipo, messaggio):
        self.idTicket = idTicket
        self.idAutore = utente.idUtente
        self.autore = utente.username
        self.tipo = tipo
        self.messaggio = messaggio
        self.dataApertura = datetime.now()
        self.stato = 'In attesa'


class GestoreTicket:
    def __init__(self):
        self.tickets = []

    def apriTicket(self, utente):
        verifica(utente, ['dipendente'])
        tipo = input('Tipo (Ferie/Problema/Generica): ').strip().capitalize()
        messaggio = input('Messaggio: ').strip()
        
        if tipo not in ['Ferie', 'Problema', 'Generica'] or not messaggio:
            raise ValueError('Tipo o messaggio non valido')
        ticket = Ticket(len(self.tickets) + 1, utente, tipo, messaggio)
        self.tickets.append(ticket)
        print('Ticket aperto:', ticket.idTicket)

    def visualizzaTicket(self, utente):
        verifica(utente, ['manager'])
        if not self.tickets:
            print('Nessun ticket presente')
        for t in self.tickets:
            print(f'{t.idTicket} | {t.autore} (ID {t.idAutore}) | {t.dataApertura:%d/%m/%Y %H:%M} | {t.tipo} | {t.stato} | {t.messaggio}')

    def gestisciTicket(self, utente):
        verifica(utente, ['manager'])
        idTicket = int(input('ID ticket: '))
        decisione = input('Accettato/Rifiutato: ').strip().capitalize()
        
        if decisione not in ['Accettato', 'Rifiutato']:
            raise ValueError('Decisione non valida')
        for t in self.tickets:
            if t.idTicket == idTicket:
                if t.stato != 'In attesa':
                    raise ValueError('Ticket già valutato')
                t.stato = decisione
                print('Ticket aggiornato')
                return
        raise ValueError('Ticket non trovato')
