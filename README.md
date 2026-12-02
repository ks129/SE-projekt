# UX põhitõed – rühm „Uudik“

Aine LTAT.03.002 Sissejuhatus erialasse veebilehe rühmatöö.

**Valmis leht:** <https://first.cs.ut.ee/~karlissuvi>

## Mida veebileht tutvustab?

Veebilehe teemaks on kasutajakogemuse (UX) elementide õpetamine. Üks alaleht on näide halvast UX-ist (näiteks keelatud nupp, millest pole aru saada, et see on keelatud, halb värvikontrast, liiga palju hüpikaknaid ja arusaamatud veateated). Teine alaleht on näide heast UX-ist. Pealeht selgitab mõlemaid näiteid lahti.

Peamine funktsionaalsus, mille kaudu selgitame, on kontaktivorm. Hea UX lehel kontrollib JavaScript vormi välju, näitab selgeid veateateid ja saadab vormi Pythoni backendile.

Kontaktivormi vastuste salvestamiseks on Pythonil ehitatud backend, millega suhtlemine käib JavaScripti kaudu. See salvestab vastused SQLite andmebaasi. Lisaks on kasutajakontod (mida saab lihtsuse huvides lisada ainult käsureaskriptiga `add_user.py`), millega saab küsida vastuste JSON-it (autentimiseks Basic Auth).

## Tiimiliikmed

- Joosep Priske
- Karlis Suvi
- Marten Leosk

## Tööjaotus

| Ülesanne | Vastutaja |
|---|---|
| Pealeht | Joosep Priske |
| Kontaktivormi saatmise funktsionaalsus | Joosep Priske |
| Halva UX-i alaleht | Marten Leosk |
| Kujunduse ühtlustamine | Marten Leosk |
| Veebilehe üles seadmine | Marten Leosk |
| Hea UX-i alaleht | Karlis Suvi |
| UX elementide valimine, dokumentatsioon, GitHubi repo | Karlis Suvi |
| Pythoni backend | Joosep Priske, Marten Leosk |


## Failide struktuur

```
public_html/
├── index.html          pealeht
├── halb-ux.html        halva UX-i näide
├── hea-ux.html         hea UX-i näide
├── css/
│   ├── uldine.css      kõigi lehtede ühine stiil
│   ├── pealeht.css     pealehe stiil
│   ├── halb-ux.css     halva UX-i lehe stiil
│   └── hea-ux.css      hea UX-i lehe stiil
├── js/
│   ├── halb-ux.js      hüpikaknad ja halva vormi käitumine
│   └── hea-ux.js       hea vormi kontrollimine ja saatmine
├── pildid/
│   └── halb-vs-hea-vorm.svg
└── cgi-bin/            Pythoni backend
    ├── .htaccess       edastab Authorization päise skriptidele
    ├── contact.py      kontaktivormi saatmise töötlemine
    ├── submissions.py  saadetud vastuste väljastamine 
    └── status.py       näitab, kas backend töötab
data/                   SQLite andmebaasi põhi
add_user.py             uue kasutaja lisamine andmebaasi
requirements.txt        Pythoni sõltuvused
```

## Saadetud vastuste vaatamine
Veebilehe graafiline pool ei kuva kontaktivormi saadetud vastuseid. Neid on võimalik vaadata JSON kujul otse läbi API.

Esiteks tuleb lisada andmebaasi uus kasutaja `python3 add_user.py` (see käsk käivitada virtuaalkeskkonnas). Seejärel tuleb mõne REST API kliendiga (näiteks Postman) teha GET päring lehele `https://first.cs.ut.ee/~karlissuvi/cgi-bin/submissions.py` ning eelnevalt tehtud kasutaja andmed saata kaasa *Basic Auth* meetodil.

## Ülesseadmine
Veebirakenduse kasutamiseks on vaja kopeerida tühi andmebaas õigesse kohta, kust skriptid neile ligi saavad. Seda saab teha käsuga (repositooriumi juurkaustast):
```
cp data/data.db /var/lib/web_data/karlissuvi/data.db
```
