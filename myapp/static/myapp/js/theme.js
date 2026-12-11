const root = document.documentElement;
const savedTheme = localStorage.getItem("portfolio-theme");

if (savedTheme === "light") {
  root.classList.add("theme-light");
}

document.addEventListener("DOMContentLoaded", () => {
  const toggle = document.querySelector(".theme-toggle");
  const themeColor = document.querySelector('meta[name="theme-color"]');

  if (!toggle) {
    themeColor.setAttribute(
      "content",
      root.classList.contains("theme-light") ? "#f4efe7" : "#080808",
    );
    return;
  }

  function updateThemeControl() {
    const isLight = root.classList.contains("theme-light");
    const nextTheme = isLight ? "dark" : "light";

    toggle.setAttribute("aria-label", `Pull lamp to switch to ${nextTheme} theme`);
    toggle.setAttribute("title", `Pull lamp to switch to ${nextTheme} theme`);
    themeColor.setAttribute("content", isLight ? "#f4efe7" : "#080808");
  }

  updateThemeControl();
  toggle.addEventListener("click", () => {
    const isLight = root.classList.toggle("theme-light");
    localStorage.setItem("portfolio-theme", isLight ? "light" : "dark");
    updateThemeControl();
    toggle.classList.add("is-pulled");
    window.setTimeout(() => toggle.classList.remove("is-pulled"), 250);
  });
});
