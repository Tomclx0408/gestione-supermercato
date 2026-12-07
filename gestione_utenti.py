# PA01 - Utenti, login e autorizzazioni
from hashlib import pbkdf2_hmac
from secrets import token_hex
from getpass import getpass


def crea_hash(password, sale):
    # Calcola l'hash della password con una funzione standard di Python.
    return pbkdf2_hmac('sha256', password.encode(), sale.encode(), 600000).hex()


def verifica(utente, ruoli):
    if utente is None or utente.ruolo not in ruoli:
        raise PermissionError('Accesso negato')


class Utente:
    def __init__(self, idUtente, username, password, ruolo):
        self.idUtente = idUtente
        self.aggiorna(username, password, ruolo)

    def aggiorna(self, username, password, ruolo):
        self.username = username
        self.sale = token_hex(16)
        self.passwordHash = crea_hash(password, self.sale)
        self.ruolo = ruolo


class GestoreAccount:
    def __init__(self):
        self.utenti = [Utente(1, 'dipendente', 'dipendente123', 'dipendente'),
                       Utente(2, 'manager', 'manager123', 'manager'),
                       Utente(3, 'admin', 'admin123', 'admin')]
        self.prossimoId = 4

    def autentica(self, username, password):
        for u in self.utenti:
            if u.username == username and u.passwordHash == crea_hash(password, u.sale):
                return u
        raise ValueError('Credenziali non valide')

    def cerca(self, idUtente):
        for u in self.utenti:
            if u.idUtente == idUtente:
                return u
        raise ValueError('Account non trovato')

    def gestisciAccount(self, utente):
        verifica(utente, ['admin'])
        for u in self.utenti:
            print(u.idUtente, u.username, u.ruolo)
        scelta = input('1. Crea  2. Modifica  3. Elimina  0. Indietro: ')
        if scelta == '0':
            return
        if scelta not in ['1', '2', '3']:
            raise ValueError('Scelta non valida')
        account = None
        if scelta in ['2', '3']:
            account = self.cerca(int(input('ID account: ')))
        if scelta == '3':
            if account == utente:
                raise ValueError('Non puoi eliminare il tuo account attivo')
            self.utenti.remove(account)
        else:
            username = input('Username: ').strip()
            password = getpass('Nuova password: ')
            ruolo = input('Ruolo (dipendente/manager/admin): ').strip().lower()
            if not username or username == '0' or len(password) < 8:
                raise ValueError('Username non valido o password troppo corta (minimo 8)')
            if ruolo not in ['dipendente', 'manager', 'admin']:
                raise ValueError('Ruolo non valido')
            for u in self.utenti:
                if u.username == username and u != account:
                    raise ValueError('Username già utilizzato')
            if account == utente and ruolo != 'admin':
                raise ValueError('Non puoi rimuovere il tuo ruolo di amministratore')
            if account is None:
                self.utenti.append(Utente(self.prossimoId, username, password, ruolo))
                self.prossimoId += 1
            else:
                account.aggiorna(username, password, ruolo)
        print('Operazione completata')
