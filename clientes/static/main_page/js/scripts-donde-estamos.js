function initMap() {
    const chileLimpio = { lat: -42.5741, lng: -73.9876 };
    const map = new google.maps.Map(document.getElementById('map'), {
      zoom: 10,
      center: chileLimpio
    });
    const marker = new google.maps.Marker({
      position: chileLimpio,
      map: map
    });
  }
  