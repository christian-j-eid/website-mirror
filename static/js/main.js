if (history.scrollRestoration) history.scrollRestoration = "manual";
history.replaceState(null, "", window.location.pathname);
document.documentElement.style.scrollBehavior = "auto";
window.scrollTo(0, 0);
requestAnimationFrame(() => { document.documentElement.style.scrollBehavior = ""; });

// Theme toggle
const root = document.documentElement;

function getTheme() {
  return root.getAttribute("data-theme") === "dark" ? "dark" : "light";
}

function applyTheme(theme) {
  if (theme === "dark") {
    root.setAttribute("data-theme", "dark");
  } else {
    root.removeAttribute("data-theme");
  }
  localStorage.setItem("theme", theme);
  if (toggleBtn) toggleBtn.textContent = theme === "dark" ? "☀" : "☾";
}

const toggleBtn = document.getElementById("theme-toggle");
if (toggleBtn) {
  toggleBtn.textContent = getTheme() === "dark" ? "☀" : "☾";
  toggleBtn.addEventListener("click", () => applyTheme(getTheme() === "dark" ? "light" : "dark"));
}

// Fade-in on scroll
const observer = new IntersectionObserver(
  (entries) => entries.forEach((e) => e.isIntersecting && e.target.classList.add("visible")),
  { threshold: 0.1 }
);
document.querySelectorAll(".fade-in").forEach((el) => observer.observe(el));

// Active nav link on scroll
const sections = document.querySelectorAll("section[id]");
const navLinks = document.querySelectorAll(".nav-links a");

const sectionObserver = new IntersectionObserver(
  (entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        navLinks.forEach((a) => a.classList.remove("active"));
        const active = document.querySelector(`.nav-links a[href="#${entry.target.id}"]`);
        if (active) active.classList.add("active");
      }
    });
  },
  { rootMargin: "-40% 0px -55% 0px" }
);

sections.forEach((s) => sectionObserver.observe(s));
