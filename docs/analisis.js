// Mismos pares de proyección y resultado que en Fanteam-nba/evaluacion.sql.
const muestras = {
  A: [[30,34],[28,24],[31,31]],
  B: [[24,23],[25,null],[28,29]],
  C: [[6,0],[12,13],[14,null]]
};
const filtro = document.querySelector("#pendiente");
const panel = document.querySelector("#barras");

function actualizar() {
  panel.replaceChildren();
  for (const [jugador, valores] of Object.entries(muestras)) {
    const puntos = valores.filter(([,real], i) => real !== null &&
      !(jugador === "C" && i === 0 && filtro.checked));
    const media = puntos.reduce((s,[prev,real]) => s + Math.abs(real - prev), 0) / puntos.length;
    const fila = document.createElement("div");
    fila.className = "metric";
    const barra = document.createElement("span");
    const relleno = document.createElement("b");
    relleno.style.width = media / 4 * 100 + "%";
    barra.append(relleno);
    const detalle = document.createElement("code");
    detalle.textContent = media.toFixed(2) + " pts · " + puntos.length + (puntos.length === 1 ? " caso" : " casos");
    fila.append(jugador, barra, detalle);
    panel.append(fila);
  }
  document.querySelector("#explica").textContent = filtro.checked
    ? "Al omitir el cero, C solo tiene un caso evaluado. El error baja a 1 punto porque se excluyó el mayor error."
    : "Para C, los errores absolutos son 6 y 1. El cero es un resultado válido y el promedio es 3.50 puntos.";
}
filtro.addEventListener("change", actualizar);
actualizar();