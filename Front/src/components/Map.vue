<script>
export default {
    mounted() {
        ymaps.ready(() => {
            const shops = [
            { coords: [53.376505, 58.970608], name: "HQ NEURON", addr: "ул. Галиуллина, 16" },
            { coords: [53.378, 58.972], name: "NEURON LAB", addr: "ул. Ленина, 42" }
            ];
            const map = new ymaps.Map("map", { center: shops[0].coords, zoom: 14 });
            shops.forEach(s => {
            map.geoObjects.add(new ymaps.Placemark(s.coords, {
                balloonContent: `<b>${s.name}</b><br>${s.addr}`
            }, { preset: 'islands#redDotIcon' }));
            });
        });
    }
}
</script>

<template>
    <section id="map-section" class="py-5">
  <div class="container">
    <h2 class="section-title">Пункты самовывоза</h2>
    <p class="text-center mb-4">Кликните на карту, чтобы рассчитать доставку</p>
    <div id="map" style="height: 400px; border-radius: 16px; overflow: hidden;"></div>
    <div id="map-results" class="mt-4"></div>
  </div>
</section>
</template>