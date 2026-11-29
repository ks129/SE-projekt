/* avab hüpikaknad*/
function avaPopupid() {
    document.getElementById("popup1").style.display = "block";
    document.getElementById("popup2").style.display = "block";
    document.getElementById("popup3").style.display = "block";
}
/* sulgeb id-ga ette antud hüpikaknad */
function sulgePopup(id) {
    document.getElementById(id).style.display = "none";
}

function avaVeateade() {
    document.getElementById("popup4").style.display = "block";
}
function avaReklaamid() {
    document.getElementById("popup5").style.display = "block";
    document.getElementById("popup6").style.display = "block";
}
/* kuvab lehe avamisel reklaamid */
window.addEventListener("DOMContentLoaded", avaReklaamid);