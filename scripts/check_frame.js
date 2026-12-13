// Evaluate in a rendered, fixed-size document after the relevant state settles.
// Returns locations only. Inspect the screenshot to decide what should be visible.
(() => {
  const root = document.documentElement;
  const viewport = { left: 0, top: 0, right: root.clientWidth, bottom: root.clientHeight };
  const issues = [];
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  const range = document.createRange();
  const outside = (r, box, axis) => axis === "x"
    ? r.left < box.left - 1 || r.right > box.right + 1
    : r.top < box.top - 1 || r.bottom > box.bottom + 1;

  for (let node = walker.nextNode(); node; node = walker.nextNode()) {
    const el = node.parentElement;
    if (!node.data.trim() || getComputedStyle(el).visibility !== "visible") continue;
    range.selectNodeContents(node);
    const lines = Array.from(range.getClientRects()).filter(r => r.width && r.height);
    if (!lines.length) continue;
    const reasons = new Set();
    if (lines.some(r => outside(r, viewport, "x") || outside(r, viewport, "y"))) {
      reasons.add("viewport");
    }
    for (let p = el; p; p = p.parentElement) {
      const style = getComputedStyle(p);
      if (style.opacity === "0") { reasons.clear(); break; }
      if (style.display === "inline") continue;
      const box = p.getBoundingClientRect();
      for (const axis of ["x", "y"]) {
        const overflow = axis === "x" ? style.overflowX : style.overflowY;
        if (["hidden", "clip"].includes(overflow) && lines.some(r => outside(r, box, axis))) {
          reasons.add("clipped-" + axis);
        }
      }
    }
    if (reasons.size) {
      const { left, top, right, bottom } = range.getBoundingClientRect();
      issues.push({ element: el.localName, bounds: [left, top, right, bottom].map(Math.round),
        reasons: Array.from(reasons) });
    }
  }
  return { viewport, issues };
})()
