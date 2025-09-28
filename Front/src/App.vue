<script>
import Products from './components/Products.vue';
import Configurator from './components/Configurator.vue';
import Faqs from './components/Faqs.vue';
import Map from './components/Map.vue';
import Contact from './components/Contact.vue';

export default {
  components: {
    Products,
    Configurator,
    Faqs,
    Map,
    Contact
  },
  data() {
    return {

    }
  },
}
</script>

<template>
  
<!-- Products -->
<Products />

<!-- Конфигуратор -->
<Configurator />

<!-- FAQ -->
<Faqs />

<!-- Карта -->
<Map />

<!-- Contact -->
<Contact />

</template>

