"use strict";
const source = document.querySelector("#source");
const preview = document.querySelector("#preview");
const inspector = document.querySelector("#inspector");
const status = document.querySelector("#status");
const sample = source.value;
const MAX_BYTES = 1000000, MAX_NODES = 10000, MAX_DEPTH = 64;
function parseXml(text) {
  if (new TextEncoder().encode(text).length > MAX_BYTES) throw Error("Input exceeds size limit");
  if (/<!DOCTYPE/i.test(text)) throw Error("DOCTYPE is forbidden");
  const doc = new DOMParser().parseFromString(text, "application/xml");
  if (doc.doctype || doc.getElementsByTagNameNS("*", "parsererror").length) throw Error("Invalid XML");
  let count = 0;
  const stack = [[doc.documentElement, 1]];
  while (stack.length) {
    const [element, depth] = stack.pop();
    if (++count > MAX_NODES || depth > MAX_DEPTH) throw Error("Layout exceeds structure limits");
    for (const child of element.children) stack.push([child, depth + 1]);
  }
  return doc.documentElement;
}
function render() {
  preview.replaceChildren();
  inspector.textContent = "";
  try {
    const root = parseXml(source.value);
    const lines = [];
    let shown = 0;
    function build(element, depth) {
      if (++shown > 150) return null;
      const item = document.createElement("div");
      item.className = "component";
      const title = document.createElement("strong");
      title.textContent = element.localName;
      item.append(title);
      const label = element.getAttribute("text") || element.getAttribute("title") || element.getAttribute("Content") || element.getAttributeNS("http://schemas.android.com/apk/res/android","text") || "";
      const value = document.createElement("p");
      value.textContent = label;
      item.append(value);
      lines.push("  ".repeat(depth) + element.nodeName + " " + JSON.stringify(Array.from(element.attributes, a => [a.name, a.value])));
      if (shown < 150) for (const child of element.children) {
        if (shown >= 150) break;
        const view = build(child, depth + 1);
        if (view) item.append(view);
      }
      return item;
    }
    preview.append(build(root, 0));
    inspector.textContent = lines.join("\n");
    status.textContent = "Well-formed XML; preview limited to 150 elements. Schema validation is available through the CLI.";
  } catch (error) {
    status.textContent = error.message;
  }
}
source.addEventListener("input", render);
document.querySelector("#sample").addEventListener("click", () => { source.value = sample; render(); });
document.querySelector("#file").addEventListener("change", async (event) => {
  const file = event.target.files[0];
  if (!file) return;
  if (file.size > MAX_BYTES) { status.textContent = "File exceeds size limit"; return; }
  try { source.value = await file.text(); render(); } catch { status.textContent = "Cannot read file"; }
});
document.querySelector("#export").addEventListener("click", () => {
  try {
    parseXml(source.value);
    const url = URL.createObjectURL(new Blob([source.value], {type:"application/xml"}));
    const a = document.createElement("a");
    a.href = url; a.download = "layout.xml"; a.click(); setTimeout(() => URL.revokeObjectURL(url), 1000);
  } catch (error) { status.textContent = error.message; }
});
render();

const componentNames = new Set(["Header", "Card", "Button"]);
function addComponent(name) {
  try {
    if (!componentNames.has(name)) throw Error("Unsupported component");
    const root = parseXml(source.value);
    if (root.localName !== "Layout" || root.namespaceURI) throw Error("Palette supports generic Layout only");
    const node = root.ownerDocument.createElement(name);
    node.setAttribute("text", name);
    root.append(node);
    const next = new XMLSerializer().serializeToString(root.ownerDocument);
    parseXml(next);
    source.value = next;
    render();
  } catch (error) { status.textContent = error.message; }
}
for (const button of document.querySelectorAll("[data-component]")) {
  button.addEventListener("click", () => addComponent(button.dataset.component));
  button.addEventListener("dragstart", event => {
    event.dataTransfer.setData("text/plain", button.dataset.component);
    event.dataTransfer.effectAllowed = "copy";
  });
}
for (const target of [preview, document.querySelector("#drop-zone")]) {
  target.addEventListener("dragenter", event => { event.preventDefault(); target.classList.add("drop-active"); });
  target.addEventListener("dragover", event => {
    event.preventDefault();
    event.dataTransfer.dropEffect = "copy";
    target.classList.add("drop-active");
  });
  target.addEventListener("dragleave", event => {
    if (!target.contains(event.relatedTarget)) target.classList.remove("drop-active");
  });
  target.addEventListener("drop", event => {
    event.preventDefault();
    target.classList.remove("drop-active");
    addComponent(event.dataTransfer.getData("text/plain"));
  });
}
document.addEventListener("dragend", () => {
  for (const target of document.querySelectorAll(".drop-active")) target.classList.remove("drop-active");
});
document.querySelector("#device").addEventListener("change", event => {
  preview.classList.remove("fluid", "phone", "tablet", "desktop");
  if (["fluid","phone","tablet","desktop"].includes(event.target.value)) preview.classList.add(event.target.value);
});
