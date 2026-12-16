
(function () {
  var data = window.PORTAL || {listings: []};
  var form = document.getElementById("filters");
  var cards = document.getElementById("cards");
  if (!form || !cards) return;
  var nodes = [].slice.call(cards.querySelectorAll(".card"));
  var count = document.getElementById("count");
  var empty = document.getElementById("empty");
  var panel = document.getElementById("map-panel");
  function apply() {
    var market = form.market.value;
    var use = (form.use.value || "").toLowerCase();
    var sq = parseFloat(form.sqmin.value);
    var rent = parseFloat(form.rentmax.value);
    var shown = 0;
    nodes.forEach(function (card) {
      var ok = true;
      if (market && card.getAttribute("data-market") !== market) ok = false;
      if (use && (card.getAttribute("data-use") || "").indexOf(use) < 0) ok = false;
      var size = parseFloat(card.getAttribute("data-sqft"));
      if (!isNaN(sq) && (isNaN(size) || size < sq)) ok = false;
      var price = parseFloat(card.getAttribute("data-rent"));
      if (!isNaN(rent) && (isNaN(price) || price > rent)) ok = false;
      card.hidden = !ok;
      if (ok) shown += 1;
    });
    if (count) count.textContent = shown + (shown === 1 ? " property" : " properties");
    if (empty) empty.hidden = shown !== 0;
  }
  form.addEventListener("input", apply);
  cards.addEventListener("click", function (event) {
    var card = event.target.closest ? event.target.closest(".card") : null;
    if (!card || !panel) return;
    var src = card.getAttribute("data-map") || "";
    if (src.indexOf("export/embed") >= 0) {
      panel.innerHTML = '<iframe title="Map" src="' + src + '"></iframe>';
    } else if (src) {
      panel.innerHTML = '<p class="map-note">This listing has no pin yet.</p><p><a href="' + src + '">Open the address on OpenStreetMap</a></p>';
    }
  });
  apply();
})();
