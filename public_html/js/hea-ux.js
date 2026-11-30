/*
 * hea-ux.js – hea kasutajakogemuse näite kontaktivormi loogika (hea-ux.html).
 *
 * Mida see teeb:
 *   1) kontrollib välju ja näitab selget veateadet välja all;
 *   2) hoiab "Saada" nuppu keelatuna, kuni vorm on korrektselt täidetud,
 *      ja selgitab nupu all, miks see on keelatud;
 *   3) küsib enne vormi tühjendamist kinnitust;
 *   4) saadab vormi JavaScriptiga (fetch) Pythoni backendile ja näitab tulemust.
 *
 * Autorid: rühm „Uudik“ (hea UX leht: Karlis Suvi); kirjutatud tehisintellekti
 * Claude (Anthropic) abiga.
 * Allikad:
 *   - Vormi kontrollimine (Constraint Validation API):
 *     https://developer.mozilla.org/en-US/docs/Web/HTML/Constraint_validation
 *   - fetch(): https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch
 *   - FormData: https://developer.mozilla.org/en-US/docs/Web/API/FormData
 *   - Object.fromEntries: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/fromEntries
 *   - JSON.stringify: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON/stringify
 *   - Response.json(): https://developer.mozilla.org/en-US/docs/Web/API/Response/json
 */

// Veateated iga välja jaoks (võti on välja id)
const VEATEATED = {
    name: "Palun sisesta oma nimi.",
    email: "Palun sisesta e-maili aadress kujul nimi@domeen.ee.",
    message: "Palun kirjuta sõnum, et teaksime, millega saame aidata."
};
const SERVERI_VIGA = "Sõnumi saatmine ebaõnnestus serveri vea tõttu. "
                + "Sinu tekst on alles - proovi mõne minuti pärast uuesti.";

document.addEventListener("DOMContentLoaded", function () {
    const vorm = document.getElementById("hea-vorm");
    const valjad = vorm.querySelectorAll("input, textarea");
    const saadaNupp = document.getElementById("saada-nupp");
    const vihje = document.getElementById("saada-vihje");
    const olek = document.getElementById("saatmise-olek");

    // Kontrollib ühte välja ja näitab vajadusel veateadet.
    // naitaViga = false korral uuendatakse ainult olekut, teadet ei näidata
    // (et kasutajale ei karjutaks enne, kui ta on väljale jõudnud).
    function kontrolliValja(vali, naitaViga) {
        const veaKoht = document.getElementById(vali.id + "-viga");
        const korras = vali.checkValidity();

        if (naitaViga && veaKoht) {
            veaKoht.textContent = korras ? "" : VEATEATED[vali.id];
            vali.classList.toggle("vigane", !korras);
            vali.setAttribute("aria-invalid", korras ? "false" : "true");
        }
        return korras;
    }

    // Lubab või keelab "Saada" nupu ja selgitab, miks see on keelatud
    function uuendaNuppu() {
        const korras = vorm.checkValidity();
        saadaNupp.disabled = !korras;
        vihje.textContent = korras
            ? ""
            : "Saatmiseks täida kõik tärniga (*) märgitud väljad.";
    }

    // Näitab serveri tagastatud vead (kujul {"väli": "teade"}) vastava välja all.
    // Kui ükski viga ei kuulu konkreetsele väljale, näidatakse üldist veateadet.
    function naitaServeriVead(vead) {
        let valjaVigu = false;

        Object.keys(vead).forEach(function (nimi) {
            const vali = vorm.elements[nimi];
            const veaKoht = document.getElementById(nimi + "-viga");
            if (vali && veaKoht) {
                // Eelistame oma sõbralikumat teadet, muidu kasutame serveri oma
                veaKoht.textContent = VEATEATED[nimi] || vead[nimi];
                vali.classList.add("vigane");
                vali.setAttribute("aria-invalid", "true");
                valjaVigu = true;
            }
        });

        olek.classList.add("ebaonnestus");
        if (valjaVigu) {
            olek.textContent = "Sõnumit ei saadetud. Paranda punasega märgitud väljad.";
            // Viime kasutaja kohe esimese vigase välja juurde
            vorm.querySelector(".vigane").focus();
        } else {
            olek.textContent = SERVERI_VIGA;
        }
    }

    // Kui kasutaja lahkub väljalt, kontrollime seda ja näitame viga.
    // Trükkimise ajal kaob viga kohe, kui väli on korras.
    valjad.forEach(function (vali) {
        vali.addEventListener("blur", function () {
            kontrolliValja(vali, true);
        });
        vali.addEventListener("input", function () {
            if (vali.classList.contains("vigane")) {
                kontrolliValja(vali, true);
            }
            uuendaNuppu();
        });
    });

    // "Tühjenda" küsib enne kinnitust, et kasutaja ei kaotaks teksti kogemata
    document.getElementById("tuhjenda-nupp").addEventListener("click", function () {
        if (confirm("Kas soovid kõik väljad tühjendada? Sisestatud tekst kustub.")) {
            vorm.reset();
            valjad.forEach(function (vali) {
                vali.classList.remove("vigane");
                vali.removeAttribute("aria-invalid");
                const veaKoht = document.getElementById(vali.id + "-viga");
                if (veaKoht) {
                    veaKoht.textContent = "";
                }
            });
            olek.textContent = "";
            uuendaNuppu();
        }
    });

    // Vormi saatmine JavaScriptiga, et leht ei laeks uuesti
    vorm.addEventListener("submit", function (sundmus) {
        sundmus.preventDefault();

        // Igaks juhuks kontrollime kõik väljad veel kord üle
        let koikKorras = true;
        valjad.forEach(function (vali) {
            if (!kontrolliValja(vali, true)) {
                koikKorras = false;
            }
        });
        if (!koikKorras) {
            return;
        }

        // Anname kohe tagasisidet, et saatmine käib
        saadaNupp.disabled = true;
        saadaNupp.textContent = "Saadan…";
        olek.className = "olek";
        olek.textContent = "";

        // Saadame andmed JSON formaadis,
        // mida Pythoni CGI skript saab lihtsalt lugeda
        fetch(vorm.getAttribute("action"), {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(
                Object.fromEntries(new FormData(vorm))
            )
        })
            .then(function (vastus) {
                if (vastus.ok) {
                    olek.classList.add("onnestus");
                    olek.textContent = "Aitäh! Sinu sõnum on saadetud. Vastame esimesel võimalusel.";
                    vorm.reset();
                    return;
                }

                return vastus.json()
                    .catch(function () {
                        return {};
                    })
                    .then(function (sisu) {
                        naitaServeriVead(sisu.errors || {});
                    });
            })
            .catch(function () {
                // Selge veateade: mis juhtus ja mida kasutaja saab teha.
                // Sisestatud tekst jääb alles, et seda ei peaks uuesti kirjutama.
                olek.classList.add("ebaonnestus");
                olek.textContent = SERVERI_VIGA;
            })
            .finally(function () {
                saadaNupp.textContent = "Saada";
                uuendaNuppu();
            });
    });

    // Lehe avamisel on vorm tühi, seega on nupp keelatud ja vihje nähtav
    uuendaNuppu();
});