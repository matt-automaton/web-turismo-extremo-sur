document.getElementById('postulacion-form').addEventListener('submit', function(event) {
    event.preventDefault();
    let valid = true;
    const formData = new FormData(event.target);

    // Validaciones adicionales aquí
    if (valid) {
        const cartaPostulacion = `
 
            <p><strong>RUT:</strong> ${formData.get('rut')}</p>
            <p><strong>Nombre:</strong> ${formData.get('nombre')}</p>
            <p><strong>Apellido Paterno:</strong> ${formData.get('apellido-paterno')}</p>
            <p><strong>Apellido Materno:</strong> ${formData.get('apellido-materno')}</p>
            <p><strong>Edad:</strong> ${formData.get('edad')}</p>
            <p><strong>Correo Electrónico:</strong> ${formData.get('email')}</p>
            <p><strong>Fono de Contacto:</strong> ${formData.get('fono')}</p>
        `;
        document.getElementById('carta-postulacion').innerHTML = cartaPostulacion;
    }
});

document.getElementById("email").addEventListener("input", function() {
    var email = this.value;
    var domain = email.substring(email.lastIndexOf("@") + 1);

    if (domain.endsWith(".com") || domain.endsWith(".cl")) {
        // Valid email domain
        this.setCustomValidity("");
    } else {
        // Invalid email domain
        this.setCustomValidity("El dominio del correo electrónico debe terminar con .com o .cl.");
    }
});

document.addEventListener('DOMContentLoaded', function () {
    // Coordenadas de Chiloé 
    const lat = -42.6000;
    const lon = -73.8000;

    // URL de la API de Open-Meteo para los próximos 14 días
    const api_url = `https://api.open-meteo.com/v1/forecast?latitude=${lat}&longitude=${lon}&daily=temperature_2m_max,temperature_2m_min,precipitation_sum&timezone=auto&forecast_days=14`;

    fetch(api_url)
        .then(response => response.json())
        .then(data => {
            const daily = data.daily;
            const climaContainer = document.getElementById('clima-container');

            let weatherHtml = '';

            for (let i = 0; i < daily.time.length; i++) {
                weatherHtml += `
                    <div class="clima-card">
                        <h5>${new Date(daily.time[i]).toLocaleDateString()}</h5>
                        <p>Temperatura Máxima: ${daily.temperature_2m_max[i]}°C</p>
                        <p>Temperatura Mínima: ${daily.temperature_2m_min[i]}°C</p>
                        <p>Precipitación: ${daily.precipitation_sum[i]} mm</p>
                    </div>
                `;
            }

            climaContainer.innerHTML = weatherHtml;
        })
        .catch(error => {
            console.error('Error al obtener los datos del clima:', error);
        });
});