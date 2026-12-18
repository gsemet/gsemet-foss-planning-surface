// Loaded in <head>: applies the saved theme before the first paint (dark when nothing is saved).
(function () {
  var theme = "dark";
  try { theme = localStorage.getItem("site-theme") === "light" ? "light" : "dark"; } catch (e) { /* storage refused: dark */ }
  document.documentElement.setAttribute("data-theme", theme);
})();
