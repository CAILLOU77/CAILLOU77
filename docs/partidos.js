// Los cuatro casos proceden de marcador-csv/ejemplos/partidos.csv.
const partidos = [
  ["002", "Montaña", "Puerto", "0 – 0", "Conservar", "Los dos ceros son válidos. El partido terminó en empate."],
  ["005", "Norte", "Montaña", "1 – ?", "Revisar", "Falta el marcador visitante. El gol local se conserva."],
  ["004", "Puerto", "Sol", "1 – 3", "Duplicada", "El registro anterior tiene el mismo ID, los mismos equipos y el mismo resultado."],
  ["003", "Sol", "Bahía", "? – ?", "Revisar", "Los dos goles están vacíos. No podemos dar por hecho un empate."]
];
let indice = 0;
const campo = nombre => document.getElementById(nombre);
const siguiente = campo("siguiente");
const opciones = document.querySelectorAll(".opciones button");
function cargarPartido(){
  const [id, local, visita, goles] = partidos[indice];
  campo("paso").textContent = (indice+1)+" / "+partidos.length;
  campo("detalle").textContent = "ID "+id+(id==="004" ? " · Ya existe 004, Puerto 1–3 Sol" : " · Primera aparición");
  campo("local").textContent = local;
  campo("visita").textContent = visita;
  campo("goles").textContent = goles;
  campo("respuesta").textContent = "¿Qué harías con esta fila?";
  opciones.forEach(b=>b.setAttribute("aria-pressed","false"));
  siguiente.disabled = true;
  siguiente.textContent = indice===partidos.length-1 ? "Volver al inicio del ejercicio ↺" : "Siguiente partido →";
}
opciones.forEach(b=>b.onclick=()=>{
  const [, , , , solucion, razon] = partidos[indice];
  opciones.forEach(o=>o.setAttribute("aria-pressed",String(b===o)));
  campo("respuesta").textContent = (b.textContent===solucion ? "Correcto. " : "El programa elige «"+solucion+"». ")+razon;
  siguiente.disabled = false;
});
siguiente.onclick=()=>{
  indice=(indice+1)%partidos.length;
  cargarPartido();
  opciones[0].focus({preventScroll:true});
};
cargarPartido();
