// Simulando un contador de voluntarios activos
function actualizarContador() {
    const contador = document.getElementById('contador-voluntarios');
    contador.innerText = Math.floor(Math.random() * 100);
  }
  
  // Actualizar el contador cada 5 segundos
  setInterval(actualizarContador, 5000);
  