# Avvio, menu e gestione degli errori
from getpass import getpass
from gestione_utenti import GestoreAccount
from gestione_prodotti import GestoreProdotti
from gestione_ticket import GestoreTicket
from gestione_sistema import GestoreLog


def main():
    account = GestoreAccount()
    prodotti = GestoreProdotti()
    ticket = GestoreTicket()
    log = GestoreLog()
    utente = None
    print('=== GESTIONALE SUPERMERCATO ===')
    while True:
        origine = 'Login'
        try:
            if utente is None:
                username = input('\nUsername (0 per uscire): ').strip()
                if username == '0':
                    break
                utente = account.autentica(username, getpass('Password: '))
                continue
            print('\nMENU', utente.ruolo.upper(), '-', utente.username)
            
            if utente.ruolo in ['dipendente', 'manager']:
                print('1. Visualizza prodotti\n2. Modifica quantità')
            if utente.ruolo == 'manager':
                print('3. Modifica prezzo\n5. Visualizza ticket\n6. Accetta/rifiuta ticket')
            elif utente.ruolo == 'dipendente':
                print('4. Apri ticket')
            else:
                print('7. Gestione account\n8. Consulta log errori')
            scelta = input('0. Logout\nScelta: ')
            
            origine = 'Menu - scelta ' + scelta
            if scelta == '0':
                utente = None
            elif scelta == '1':
                prodotti.visualizzaProdotti(utente)
            elif scelta == '2':
                prodotti.modificaQuantita(utente)
            elif scelta == '3':
                prodotti.modificaPrezzo(utente)
            elif scelta == '4':
                ticket.apriTicket(utente)
            elif scelta == '5':
                ticket.visualizzaTicket(utente)
            elif scelta == '6':
                ticket.gestisciTicket(utente)
            elif scelta == '7':
                account.gestisciAccount(utente)
            elif scelta == '8':
                log.consultaLog(utente)
            else:
                raise ValueError('Scelta non valida')
        except (ValueError, PermissionError) as errore:
            log.registra(str(errore), origine)
            print('Errore:', errore)
    print('Arrivederci!')


if __name__ == '__main__':
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print('\nProgramma terminato')
