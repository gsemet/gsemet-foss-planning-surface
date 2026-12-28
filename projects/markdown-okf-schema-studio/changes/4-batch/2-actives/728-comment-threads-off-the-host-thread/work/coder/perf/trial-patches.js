"use strict";
/**
 * CR-663 debugger: trial edits of the replica's temporary page bundle only (never of the worktree), to
 * test each cause and to size its gain. Not the fix: no requirement, test or edit mode coverage.
 *
 * `lazy`  the selection reader numbers the whole page only when an end is not a text point.
 * `merge` the plan memory merges the spans of the planned threads once and searches them, in place of
 *         comparing every kept thread with every span. It also runs the old expression and counts the
 *         answers that differ (window.__differ), when `verify` is set.
 */

const swap = (text, from, to) => {
  if (text.split(from).length !== 2) throw new Error(`patch anchor not found once: ${from}`);
  return text.replace(from, () => to);
};

const lazy = (bundle) => {
  let text = swap(bundle, "this.number(content, 0, false);\n", "\n");
  text = swap(text, "    key(point) {\n", `    ready() {
      if (!this.numbered) { this.numbered = true; this.number(this.content, 0, false); }
    }
    edgeText(side2) {
      const visit = (node, inChrome) => {
        const chromed = inChrome || node !== this.content && this.isChrome(node);
        if (chromed) return void 0;
        const counts = this.tree.isText(node) ? /\\S/u.test(this.tree.data(node)) : isAtomicInline(this.probe(node));
        if (side2 === "start" && counts) return node;
        const children = this.tree.children(node);
        for (let step = 0; step < children.length; step += 1) {
          const found = visit(children[side2 === "start" ? step : children.length - 1 - step], chromed);
          if (found !== void 0) return found;
        }
        return counts ? node : void 0;
      };
      return visit(this.content, false);
    }
    key(point) {
      this.ready();
`);
  text = swap(text, "    mappedBeyond(key, side2) {\n", "    mappedBeyond(key, side2) {\n      this.ready();\n");
  text = swap(text, `const edgeText = side2 === "start" ? this.texts[0] : this.texts[this.texts.length - 1];`,
    "const edgeText = this.edgeText(side2);");
  text = swap(text, `return side2 === "start" ? this.order.get(node) < this.order.get(edgeText) : this.order.get(node) > this.last.get(edgeText);`,
    "return side2 === \"start\" ? this.earlier(node, edgeText) : this.earlier(edgeText, node) && !this.contains(edgeText, node);");
  text = swap(text, "    edgeText(side2) {\n", `    earlier(a, b) {
      const chain = (node) => { const nodes = []; for (let at = node; at !== void 0 && at !== this.content; at = this.tree.parent(at)) nodes.unshift(at); return nodes; };
      const one = chain(a), two = chain(b);
      let depth = 0;
      while (depth < one.length && depth < two.length && one[depth] === two[depth]) depth += 1;
      if (depth === one.length) return depth < two.length;
      if (depth === two.length) return false;
      const children = this.tree.children(depth === 0 ? this.content : one[depth - 1]);
      return children.indexOf(one[depth]) < children.indexOf(two[depth]);
    }
    edgeText(side2) {
`);
  return text;
};

const merge = (bundle, verify) => swap(bundle,
  "const touches = (entry, others, everywhere) => entry.everywhere || everywhere || entry.spans.some((span) => others.some((other) => overlap(span, other)));",
  `let mergedOf, merged;
    const before = (a, b) => a !== b && precedes(a, b);
    const found = (entry, others) => {
      if (mergedOf !== others) {
        mergedOf = others;
        merged = [];
        for (const span of [...others].sort((a, b) => a.from === b.from ? 0 : precedes(a.from, b.from) ? -1 : 1)) {
          const last = merged[merged.length - 1];
          if (last && precedes(span.from, last.to)) { if (before(last.to, span.to)) last.to = span.to; }
          else merged.push({ from: span.from, to: span.to });
        }
      }
      return entry.spans.some((span) => {
        let low = 0, high = merged.length;
        while (low < high) { const middle = low + high >> 1; if (before(merged[middle].to, span.from)) low = middle + 1; else high = middle; }
        return low < merged.length && precedes(merged[low].from, span.to);
      });
    };
    const touches = (entry, others, everywhere) => {
      const answer = entry.everywhere || everywhere || found(entry, others);
      ${verify ? "window.__asked = (window.__asked || 0) + 1; if (answer !== (entry.everywhere || everywhere || entry.spans.some((span) => others.some((other) => overlap(span, other))))) window.__differ = (window.__differ || 0) + 1;" : ""}
      return answer;
    };`);

module.exports = { lazy, merge };
