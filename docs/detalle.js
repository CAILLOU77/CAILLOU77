// Los navegadores restringen la lectura de JSON al abrir el HTML desde disco.
const jugador = document.querySelector('#jugador');
const destino = document.querySelector('#detalleNBA');
function mostrar(filas) {
  destino.replaceChildren();
  let suma = 0, casos = 0;
  for (const fila of filas.filter(f => f.jugador === jugador.value)) {
    const omitida = fila.jugador === 'C' && fila.jornada === 1 && filtro.checked;
    const linea = document.createElement('div');
    const resultado = fila.real === null ? 'Pendiente' : omitida ? 'Omitido' : fila.real;
    linea.textContent = 'J' + fila.jornada + ' · ' + fila.proyeccion + ' previstos → ' + resultado;
    if (!omitida && fila.real !== null) {
      suma += fila.real - fila.proyeccion;
      casos++;
    }
    destino.append(linea);
  }
  const media = document.createElement('strong');
  media.textContent = 'Sesgo medio · ' + (casos ? (suma/casos).toFixed(2).replace('-', '−') : 'Sin resultados');
  destino.append(media);
}
const local = Object.entries(muestras).flatMap(([jugador,pares]) =>
  pares.map(([proyeccion,real],i) => ({jugador,jornada:i+1,proyeccion,real})));
function iniciar(filas) {
  jugador.onchange = () => mostrar(filas);
  filtro.addEventListener('change', () => mostrar(filas));
  mostrar(filas);
}
if (location.protocol === 'file:') iniciar(local);
else fetch('jugadores.json').then(r => r.json()).then(datos => {
  if (datos.length !== local.length || !datos.every(d => local.some(f =>
    f.jornada === d.jornada && f.jugador === d.jugador && f.real === d.real && f.proyeccion === d.proyeccion))) {
    throw Error('Los datos no coinciden');
  }
  iniciar(datos);
}).catch(() => iniciar(local));
