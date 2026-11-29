# UX põhitõed – rühm „Uudik“

Aine LTAT.03.002 Sissejuhatus erialasse veebilehe rühmatöö.

**Valmis leht:** <https://kodu.ut.ee/~KASUTAJANIMI/> <!-- TODO: pane siia õige link pärast üleslaadimist -->

## Mida veebileht tutvustab?

Veebilehe teemaks on kasutajakogemuse (UX) elementide õpetamine. Üks alaleht on näide halvast UX-ist (näiteks keelatud nupp, millest pole aru saada, et see on keelatud, halb värvikontrast, liiga palju hüpikaknaid ja arusaamatud veateated). Teine alaleht on näide heast UX-ist. Pealeht selgitab mõlemaid näiteid lahti.

Peamine funktsionaalsus, mille kaudu selgitame, on kontaktivorm. Hea UX lehel kontrollib JavaScript vormi välju, näitab selgeid veateateid ja saadab vormi Pythoni backendile.

Kontaktivormi vastuste salvestamiseks on Pythonil ehitatud backend, millega suhtlemine käib JavaScripti kaudu. See salvestab vastused SQLite andmebaasi. Lisaks on kasutajakontod (mida saab lihtsuse huvides lisada ainult otse andmebaasi, parooli hashimine käib Argon2-ga, mida tuleb konto loomisel käsurealt kasutada), millega saab küsida vastuste JSON-it (autentimiseks Basic Auth).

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

Backendiga tegelevad peamiselt Joosep ja Marten, sest nad soovivad siduda aine Programmeerimine ja aine Sissejuhatus erialasse projektid omavahel kokku.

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
data/                   SQLite andmebaas
```
