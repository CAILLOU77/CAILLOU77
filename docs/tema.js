const tema = document.getElementById("tema");
const english = document.documentElement.lang === "en";
function cambiar(noche) {
  document.documentElement.classList.toggle("noche", noche);
  tema.textContent = noche ? (english ? "Light" : "Día") : (english ? "Dark" : "Noche");
  document.querySelector('meta[name="theme-color"]').content = noche ? "#0a2032" : "#fae4cd";
}
let noche = matchMedia("(prefers-color-scheme: dark)").matches;
try {
  const preferencia = localStorage.getItem("costa-tema");
  if (preferencia) noche = preferencia === "noche";
} catch {}
cambiar(noche);
tema.onclick = () => {
  noche = !noche;
  cambiar(noche);
  try { localStorage.setItem("costa-tema", noche ? "noche" : "dia"); } catch {}
};
