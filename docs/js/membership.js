// The VIP calculator of the membership page. Same rule as the package: one level for every 1,000 Robux.
(function () {
  "use strict";

  var ROBUX_PER_LEVEL = 1000;
  var input = document.getElementById("robux");

  function show() {
    var spent = Number(input.value);
    var intoLevel = spent % ROBUX_PER_LEVEL;
    document.getElementById("vip-spent").textContent = spent.toLocaleString("en-US");
    document.getElementById("vip-level").textContent = "VIP " + Math.floor(spent / ROBUX_PER_LEVEL);
    document.getElementById("vip-next").textContent = (ROBUX_PER_LEVEL - intoLevel).toLocaleString("en-US");
    document.getElementById("vip-bar").value = intoLevel;
  }

  input.addEventListener("input", show);
  show();
})();
