# 1. zadatak

import asyncio
from os import name
from turtle import delay

async def dohvati_podatke():
    await asyncio.sleep(3)
    podaci = [i for i in range(1,11)]
    print("Podaci dohvaćeni.")
    return podaci

async def main():
    rezultat = await dohvati_podatke()
    print(rezultat)

asyncio.run(main())

# 2. zadatak

import asyncio

async def dohvati_korisnike():
    await asyncio.sleep(3)
    print("Korisnici dohvaćeni.")
    return [
        {"id": 1, "ime": "Ana", "email": "ana@gmail.com"},
        {"id": 2, "ime": "Marko", "email": "marko@gmail.com"},
    ]

async def dohvati_proizvode():
    await asyncio.sleep(5)
    print("Proizvodi dohvaćeni.")
    return [
        {"id": 1, "naziv": "Laptop", "cijena": 1000},
        {"id": 2, "naziv": "Telefon", "cijena": 700},
    ]

async def main():
    korisnici, proizvodi = await asyncio.gather(dohvati_korisnike(), dohvati_proizvode())
    print("Korisnici:", korisnici)
    print("Proizvodi:", proizvodi)

asyncio.run(main())

# 3. zadatak

import asyncio

baza_korisnika = [
    {'korisnicko_ime': 'mirko123', 'email': 'mirko123@gmail.com'},
    {'korisnicko_ime': 'ana_anic', 'email': 'aanic@gmail.com'},
    {'korisnicko_ime': 'maja_0x', 'email': 'majaaaaa@gmail.com'},
    {'korisnicko_ime': 'zdeslav032', 'email': 'deso032@gmail.com'}
]

baza_lozinka = [
    {'korisnicko_ime': 'mirko123', 'lozinka': 'lozinka123'},
    {'korisnicko_ime': 'ana_anic', 'lozinka': 'super_teska_lozinka'},
    {'korisnicko_ime': 'maja_0x', 'lozinka': 's324SDFfdsj234'},
    {'korisnicko_ime': 'zdeslav032', 'lozinka': 'deso123'}
]

async def autorizacija(korisnik, lozinka):
    await asyncio.sleep(2)
    for zapis in baza_lozinka:
        if zapis['korisnicko_ime'] == korisnik['korisnicko_ime']:
            if zapis['lozinka'] == lozinka:
                return f"Korisnik {korisnik['korisnicko_ime']}: Autorizacija uspješna."
            break
    return f"Korisnik {korisnik['korisnicko_ime']}: Autorizacija neuspješna."

async def autentifikacija(korisnik):
    await asyncio.sleep(3)

    pronaden = None
    for zapis in baza_korisnika:
        if (zapis['korisnicko_ime'] == korisnik['korisnicko_ime']
            and zapis['email'] == korisnik['email']):
            pronaden = zapis
            break  

    if pronaden is None:
        return f"Korisnik {korisnik['korisnicko_ime']}: nije pronađen."

    return await autorizacija(pronaden, korisnik['lozinka'])

async def main():
    korisnik = {
        'korisnicko_ime': 'ana_anic', 
        'email': 'aanic@gmail.com',
        'lozinka': 'super_teska_lozinka'
    }
    rezultat = await autentifikacija(korisnik)
    print(rezultat)

asyncio.run(main())

# 4. zadatak

import asyncio
import random

async def provjeri_parnost(broj):
    await asyncio.sleep(2)
    if broj % 2 == 0:
        return f"Broj {broj} je paran." 
    return f"Broj {broj} je neparan."

async def main():
    brojevi = [random.randint(1, 100) for _ in range(10)]
    zadaci = [asyncio.create_task(provjeri_parnost(broj)) for broj in brojevi]
    rezultati = await asyncio.gather(*zadaci)
    for rezultat in rezultati:
        print(rezultat)

asyncio.run(main())

# 5. zadatak

import asyncio

async def secure_data(podaci):
    await asyncio.sleep(3)
    return {
        'prezime': podaci['prezime'],
        'broj_kartice': hash(podaci['broj_kartice']),
        'CVV': hash(podaci['CVV']),
    }

async def main():
    osjetljivi_podaci = [
    {'prezime': 'Šoštarić', 'broj_kartice': '4111111111111111', 'CVV': '123'},
    {'prezime': 'Delija',  'broj_kartice': '5500000000000004', 'CVV': '456'},
    {'prezime': 'Topalović',  'broj_kartice': '340000000000009',  'CVV': '789'},]

    zadaci = [asyncio.create_task(secure_data(p)) for p in osjetljivi_podaci]
    rezultati = await asyncio.gather(*zadaci)
    for rezultat in rezultati:
        print(rezultat)

asyncio.run(main())

# 6. zadatak

import asyncio, time

async def fetch_data(param):
    print(f"Nešto radim s {param}...")
    await asyncio.sleep(param)
    print(f'Dovršio sam s {param}.')
    return f"Rezultat za {param}"

async def main():
    task1 = asyncio.create_task(fetch_data(1)) # schedule
    task2 = asyncio.create_task(fetch_data(2)) #schedule

    result1 = await task1
    print("Fetch 1 uspješno završen.")

    await asyncio.sleep(1.1) #dajemo event loop-u vremena da završi task2

    return [result1]

t1 = time.perf_counter()
results = asyncio.run(main()) # pokretanje event loop-a
t2 = time.perf_counter()
print(results)
print(f"Vrijeme izvođenja {t2 - t1:.2f} sekunde")

# 7. zadatak

import asyncio

async def timer(name, delay):
    for i in range(delay, 0, -1):
        print(f'{name}: {i} sekundi preostalo...')
        await asyncio.sleep(1) #loop redom pokreće svaki timer do njegovog prvog await-a, svaki naiđe na sleep i suspendira se te registrira "probudi me za 1 sekundu" i vraća kontrolu loopu, sva 3 su pending - na čekanju
        #nakon 1 sekunde, loop će probuditi sve timere i oni će nastaviti s izvršavanjem, opet naiđu na sleep i opet se suspendiraju, i tako dok ne završe 
    print(f'{name}: Vrijeme je isteklo!')

async def main():
    timers = [
        asyncio.create_task(timer('Timer 1', 3)),
        asyncio.create_task(timer('Timer 2', 5)),
        asyncio.create_task(timer('Timer 3', 7))
    ] # nastaju 3 taska i zakazuju se na loopu, ali se još ne izvršavaju jer main() drži kontrolu do prvog await-a
    await asyncio.gather(*timers) # čekamo da se svi taskovi završe, i tek tada se main() funkcija završava i predaje kontrolu event loop-u

asyncio.run(main()) #ovdje se stvara event loop i pokreće se main() funkcija

#t = 3s - nakon posljednjeg sleep petlja u Timeru 1 završava i ispisuje "Vrijeme je isteklo!" i korutina se vrati, task prelazi u done
#t = 5s - Timer 2 je done
#t = 7s - Timer 3 je done

#Kad je i posljednji timer dovršen, gather je ispunjen i budi main() - ponovno running, ali nema više naredbi pa prelazi u done. asyncio.run() zatvara loop i program završava.