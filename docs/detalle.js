// Los navegadores restringen la lectura de JSON al abrir el HTML desde disco.
const jugador = document.querySelector('#jugador');
const destino = document.querySelector('#detalleNBA');
function mostrar(filas, respaldo) {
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
  if (respaldo) {
    const aviso = document.createElement('p');
    aviso.textContent = 'No se pudo validar el archivo. Se muestra la copia local del ejemplo.';
    destino.append(aviso);
  }
}
const local = Object.entries(muestras).flatMap(([jugador,pares]) =>
  pares.map(([proyeccion,real],i) => ({jugador,jornada:i+1,proyeccion,real})));
function iniciar(filas, respaldo = false) {
  const actualizarDetalle = () => mostrar(filas, respaldo);
  jugador.onchange = actualizarDetalle;
  filtro.addEventListener('change', actualizarDetalle);
  actualizarDetalle();
}

function validar(datos) {
  // Cada par jugador/jornada debe aparecer una sola vez, incluso si llegan nueve filas.
  if (!Array.isArray(datos) || datos.length !== local.length) throw Error('Cantidad incorrecta');
  const pendientes = new Map(local.map(f => [f.jugador + ':' + f.jornada, f]));
  for (const fila of datos) {
    const clave = fila.jugador + ':' + fila.jornada;
    const esperado = pendientes.get(clave);
    if (!esperado || fila.jugador !== esperado.jugador || fila.jornada !== esperado.jornada ||
        fila.proyeccion !== esperado.proyeccion || fila.real !== esperado.real) {
      throw Error('Jornada duplicada o diferente de la gráfica');
    }
    pendientes.delete(clave);
  }
  return datos.sort((a, b) => a.jornada - b.jornada);
}

if (location.protocol === 'file:') iniciar(local);
else fetch('jugadores.json').then(r => {
  if (!r.ok) throw Error('HTTP ' + r.status);
  return r.json();
}).then(validar).then(filas => iniciar(filas), () => iniciar(local, true));
