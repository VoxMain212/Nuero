<script>
export default {
    data() {
        products: []
    },
    mounted() {
        this.getProducts()
    },
    methods: {
        async getProducts() {

        }
    }
}
</script>

<template>
<section id="products" class="py-5">
  <div class="container">
    <h2 class="section-title">Популярные товары</h2>
    <div class="row g-4">
      <div class="col-md-4" v-for="(item, index) in products" :key="index">
        <div class="card product-card">
          <div class="card-image">
            <img :src="item.img" :alt="item.name">
          </div>
          <div class="card-body">
            <h5 class="card-title">{{ item.name }}</h5>
            <p class="card-text">{{ item.desc }}</p>
            <div class="d-flex justify-content-between align-items-center">
              <span class="price">{{ item.price }} ₽</span>
              <button class="btn btn-sm btn-outline-neon">В корзину</button>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>
</template>
