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

## Käivitamisjuhend

Backend on tehtud Pythoni CGI-skriptidena ja töötab ülikooli serveris `first.cs.ut.ee` (Apache). Skriptid käivitab veebiserver ise iga päringu peale, eraldi serverit käima panna ei ole vaja.

### Nõuded

- Python 3.9 või uuem (kasutatakse meetodit `str.removeprefix`)
- Pythoni teek `argon2-cffi` (vt `requirements.txt`)
- Veebiserver, mis lubab kaustas `public_html/cgi-bin` CGI-skripte käivitada ja loeb `.htaccess` faile

### 1. Kood serverisse

Ühendu serveriga ja klooni repositoorium:
```
ssh karlissuvi@first.cs.ut.ee
git clone https://github.com/ks129/SE-projekt.git
```
Kopeeri veebilehe failid avalikku kausta:
```
cp -r SE-projekt/public_html/. ~/public_html/
```

### 2. Pythoni virtuaalkeskkond ja teegid

```
python3 -m venv ~/.venv
~/.venv/bin/pip install -r SE-projekt/requirements.txt
```
Skriptide esimene rida (`#!/home/karlissuvi/.venv/bin/python3`) ütleb serverile, millise Pythoniga skripti käivitada. Kui virtuaalkeskkond on mujal või kasutajanimi on teine, tuleb see rida kõigis `cgi-bin` failides ära muuta.

### 3. Skriptid käivitatavaks

```
chmod 755 ~/public_html/cgi-bin/*.py
```

### 4. Andmebaas

Kopeeri tühi andmebaas (tabelid `submissions` ja `users`) kohta, kust skriptid seda loevad:
```
cp SE-projekt/data/data.db /var/lib/web_data/karlissuvi/data.db
```
Andmebaasi asukoht on kirjas iga skripti alguses muutujas `DB_PATH`. Teise kasutaja puhul tuleb ka see ära muuta.

### 5. Kontrolli, et backend töötab

Ava brauseris <https://first.cs.ut.ee/~karlissuvi/cgi-bin/status.py>. Kui näed teksti „Backend is running!“, on kõik korras.

### 6. Kontaktivormi saatmine

Ava <https://first.cs.ut.ee/~karlissuvi/hea-ux.html>, täida vorm ja vajuta „Saada“. Sama saab teha ka käsurealt:
```
curl -i -X POST -H "Content-Type: application/json" \
  -d '{"name":"Mari","email":"mari@ut.ee","message":"Tere"}' \
  https://first.cs.ut.ee/~karlissuvi/cgi-bin/contact.py
```
Õnnestumisel tuleb vastuseks `201 Created` ja sõnumi number. Vigaste andmete korral tuleb `400 Bad Request` ja iga vigase välja kohta veateade.

### 7. Saadetud vastuste vaatamine

Veebilehe graafiline pool saadetud vastuseid ei kuva. Neid saab vaadata JSON-kujul, kui oled sisse loginud.

Lisa esmalt serveris uus kasutaja (skript küsib kasutajanime ja parooli):
```
cd SE-projekt
~/.venv/bin/python3 add_user.py
```
Seejärel küsi vastuseid *Basic Auth* meetodil, kas `curl`-iga (parool küsitakse eraldi) või mõne REST API kliendiga, näiteks Postmaniga:
```
curl -u kasutajanimi https://first.cs.ut.ee/~karlissuvi/cgi-bin/submissions.py
```
Õige parooli korral tuleb vastuseks `{"count": ..., "submissions": [...]}`, vale parooli korral `401 Unauthorized`.

`cgi-bin` kaustas olev `.htaccess` fail (`CGIPassAuth On`) on vajalik, sest muidu ei anna Apache päist `Authorization` skriptile edasi ja sisselogimine ei õnnestu.
