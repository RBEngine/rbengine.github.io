// Puts the shared header, navigation and footer into the page. Every page loads this file.
(function () {
  "use strict";

  // The address of a page is its folder: "/", not "/index.html".
  if (/\/index\.html$/.test(location.pathname)) {
    history.replaceState(null, "", location.pathname.replace(/index\.html$/, "") + location.search + location.hash);
  }

  function load(name) {
    return fetch("/partials/" + name + ".html")
      .then(function (response) {
        if (!response.ok) throw new Error(response.status);
        return response.text();
      })
      .then(function (html) {
        document.getElementById("site-" + name).innerHTML = html;
      });
  }

  // The pages of the skills of a package mark the package.
  function markCurrentPage() {
    document.querySelectorAll("#site-nav a").forEach(function (link) {
      if (link.pathname === location.pathname) link.setAttribute("aria-current", "page");
      else if (link.pathname !== "/" && location.pathname.startsWith(link.pathname)) link.setAttribute("aria-current", "true");
    });
  }

  // On a narrow window the navigation is closed until the menu button opens it.
  function connectMenuButton() {
    var button = document.querySelector(".menu-button");
    var nav = document.getElementById("site-nav");

    function setOpen(open) {
      nav.classList.toggle("is-open", open);
      button.setAttribute("aria-expanded", String(open));
    }

    button.addEventListener("click", function () {
      setOpen(!nav.classList.contains("is-open"));
    });
    document.addEventListener("keydown", function (event) {
      if (event.key === "Escape" && nav.classList.contains("is-open")) {
        setOpen(false);
        button.focus();
      }
    });
  }

  function warn(error) {
    console.warn("A shared part of the page did not load:", error);
  }

  load("nav").then(markCurrentPage).catch(warn);
  load("header").then(connectMenuButton).catch(warn);
  load("footer").catch(warn);
})();
