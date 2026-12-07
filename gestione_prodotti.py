# PA02 - Gestione prodotti
from math import isfinite
from gestione_utenti import verifica


class Prodotto:
    def __init__(self, codice, nome, quantita, prezzo):
        self.codice = codice
        self.nome = nome
        self.quantita = quantita
        self.prezzo = prezzo


class GestoreProdotti:
    def __init__(self):
        self.prodotti = [Prodotto(101, 'Pasta', 40, 1.50),
                         Prodotto(102, 'Biscotti', 25, 2.80),
                         Prodotto(103, 'Riso', 30, 2.20)]

    def visualizzaProdotti(self, utente):
        verifica(utente, ['dipendente', 'manager'])
        print('\nCodice | Nome | Quantità | Prezzo')
        for p in self.prodotti:
            print(f'{p.codice} | {p.nome} | {p.quantita} | {p.prezzo:.2f} EUR')

    def cercaProdotto(self, codice):
        for p in self.prodotti:
            if p.codice == codice:
                return p
        raise ValueError('Prodotto non trovato')

    def modificaQuantita(self, utente):
        verifica(utente, ['dipendente', 'manager'])
        p = self.cercaProdotto(int(input('Codice prodotto: ')))
        quantita = int(input('Nuova quantità: '))
        if quantita < 0:
            raise ValueError('Quantità negativa')
        p.quantita = quantita
        print('Quantità aggiornata')

    def modificaPrezzo(self, utente):
        verifica(utente, ['manager'])
        p = self.cercaProdotto(int(input('Codice prodotto: ')))
        prezzo = float(input('Nuovo prezzo: ').replace(',', '.'))
        if not isfinite(prezzo) or prezzo < 0 or prezzo != round(prezzo, 2):
            raise ValueError('Prezzo non valido (massimo due decimali)')
        p.prezzo = prezzo
        print('Prezzo aggiornato')
