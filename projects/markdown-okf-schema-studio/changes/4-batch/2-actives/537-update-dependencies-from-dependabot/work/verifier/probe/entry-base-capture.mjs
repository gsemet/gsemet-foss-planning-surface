import { renderToString } from "@plantuml/core";
import "@plantuml/core/themes.js";
import "@plantuml/core/openiconic.js";
window.__render = (source, dark) => new Promise((resolve) => {
  const lines = source.split(String.fromCharCode(10));
  let done = false;
  renderToString(lines, (svg) => { if (!done) { done = true; resolve({ svg }); } }, (message) => { if (!done) { done = true; resolve({ error: message }); } }, { dark });
});
