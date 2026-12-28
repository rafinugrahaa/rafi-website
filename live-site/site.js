// Phone menu: close it with Escape, by tapping outside, or after choosing a page.
const menuOf = () => document.querySelector(".menu");

document.addEventListener("keydown", (event) => {
  const menu = menuOf();
  if (event.key !== "Escape" || !menu?.open) return;
  menu.open = false;
  menu.querySelector("summary").focus();
});

document.addEventListener("click", (event) => {
  const menu = menuOf();
  if (!menu?.open) return;
  if (!menu.contains(event.target) || event.target.closest(".mob a"))
    menu.open = false;
});
