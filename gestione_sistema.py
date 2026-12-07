# PA04 - Registro degli errori
from datetime import datetime
from gestione_utenti import verifica


class GestoreLog:
    def __init__(self):
        self.logs = []

    def registra(self, messaggio, origine):
        log = {'idLog': len(self.logs) + 1, 'dataOra': datetime.now(),
               'messaggio': messaggio, 'origine': origine}
        self.logs.append(log)

    def consultaLog(self, utente):
        verifica(utente, ['admin'])
        if not self.logs:
            print('Nessun errore registrato')
        for log in self.logs:
            print(log['idLog'], log['dataOra'], log['origine'], log['messaggio'])
