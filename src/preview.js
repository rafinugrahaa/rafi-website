// Only used in the private preview: shows one page at a time from the #link in the address.
const root = document.getElementById("root");

function show() {
  const key = location.hash.slice(1);
  if (key === "main") return;
  const page =
    document.getElementById(`t-${key}`) || document.getElementById("t-index");
  root.replaceChildren(page.content.cloneNode(true));
  document.title = page.dataset.title;
  scrollTo(0, 0);
}

addEventListener("hashchange", show);
show();

// The private viewer blocks normal downloads, so the whitepaper button asks the viewer to save the file.
document.addEventListener("click", async (event) => {
  const link = event.target.closest("a[download]");
  if (!link || !window.claude) return;
  event.preventDefault();
  const label = link.innerHTML;
  try {
    const downloads = await window.claude.use("downloads");
    if (!downloads) throw new Error("unavailable");
    const file = await fetch(link.getAttribute("href"));
    if (!file.ok) throw new Error(`file ${file.status}`);
    await downloads.save({ filename: link.download, data: await file.blob() });
  } catch (error) {
    console.error(error);
    link.textContent = "Not available in this preview";
    setTimeout(() => (link.innerHTML = label), 4000);
  }
});

document.addEventListener("click", (event) => {
  if (!event.target.closest(".skip")) return;
  event.preventDefault();
  document.getElementById("main")?.focus();
});
