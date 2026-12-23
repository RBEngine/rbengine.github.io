// The button that copies a text of the page. Its data-copy is the id of the element with the text.
(function () {
  "use strict";

  document.querySelectorAll("[data-copy]").forEach(function (button) {
    var source = document.getElementById(button.dataset.copy);
    var label = button.textContent;

    // Without permission for the clipboard, the text is selected so that the person can copy it.
    function select() {
      getSelection().selectAllChildren(source);
      return "Selected. Press Ctrl+C";
    }

    button.setAttribute("aria-live", "polite");
    button.addEventListener("click", function () {
      Promise.resolve()
        .then(function () { return navigator.clipboard.writeText(source.textContent); })
        .then(function () { return "Copied"; }, select)
        .then(function (message) {
          button.textContent = message;
          setTimeout(function () { button.textContent = label; }, 3000);
        });
    });
  });
})();
