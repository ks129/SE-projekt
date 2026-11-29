/*
 * halb-ux.js – halva kasutajakogemuse näidete loogika (halb-ux.html).
 *
 * Autorid: Marten Leosk (algne kood), rühm „Uudik“; eraldi faili tõstetud ja
 * kommenteeritud tehisintellekti Claude (Anthropic) abiga.
 * Allikad:
 *   - addEventListener: https://developer.mozilla.org/en-US/docs/Web/API/EventTarget/addEventListener
 *   - classList: https://developer.mozilla.org/en-US/docs/Web/API/Element/classList
 *   - DOMContentLoaded: https://developer.mozilla.org/en-US/docs/Web/API/Document/DOMContentLoaded_event
 */

// Avab hüpikakna, lisades sellele klassi "avatud" (vt halb-ux.css)
function avaAken(id) {
    document.getElementById(id).classList.add("avatud");
}

// Sulgeb hüpikakna, eemaldades klassi "avatud"
function sulgeAken(id) {
    document.getElementById(id).classList.remove("avatud");
}

// Näide 2: üks nupp avab korraga kolm hüpikakent
function avaPopupid() {
    avaAken("popup1");
    avaAken("popup2");
    avaAken("popup3");
}

// Näide 6: veateade, millest kasutaja aru ei saa
function avaVeateade() {
    avaAken("popup4");
}

// Lehe avamisel hüppavad kohe ette reklaam ja küpsiste teade
function avaReklaamid() {
    avaAken("popup5");
    avaAken("popup6");
}

// Seome sündmused alles siis, kui HTML on täielikult laaditud
document.addEventListener("DOMContentLoaded", function () {
    avaReklaamid();

    document.getElementById("popupide-nupp").addEventListener("click", avaPopupid);
    document.getElementById("veateate-nupp").addEventListener("click", avaVeateade);

    // Iga "×" nupp sulgeb akna, mille id on kirjas nupu atribuudis data-sulge
    document.querySelectorAll(".sulge").forEach(function (nupp) {
        nupp.addEventListener("click", function () {
            sulgeAken(nupp.dataset.sulge);
        });
    });

    // Halb kontaktivorm: saatmisel ei saadeta midagi, vaid näidatakse
    // arusaamatut veateadet "HTTP 400 Bad Request"
    const vorm = document.getElementById("halb-vorm");
    vorm.addEventListener("submit", function (sundmus) {
        sundmus.preventDefault();
        avaVeateade();
    });

    // "Tühjenda" kustutab kõik sisestatud andmed ilma küsimata –
    // kasutaja võib kogu kirjutatud teksti kogemata kaotada
    document.getElementById("halb-tuhjenda").addEventListener("click", function () {
        vorm.reset();
    });
});
