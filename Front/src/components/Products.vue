<script>
export default {
  data() {
    return {
      isAuthorized: false,
      is_staff: false, // ← новый флаг
      products: [],
      cartedProducts: [],
      // Данные для новой формы
      newProduct: {
        name: '',
        description: '',
        price: null,
        image: null // теперь это файл, а не строка
      },
      submitting: false,
      submitError: null,
      submitSuccess: false
    }
  },
  mounted() {
    const userJson = localStorage.getItem('user_profile');
    const token = localStorage.getItem('access_token');

    if (token && userJson) {
      this.isAuthorized = true;
      const user = JSON.parse(userJson);
      this.is_staff = user.is_staff_member || false; // ← получаем is_staff из user

      const crate = JSON.parse(localStorage.getItem('crate')) || { count: 0, products: [] };
      this.cartedProducts = crate.products || [];

      this.getProducts();
    } else {
      this.isAuthorized = false;
      this.is_staff = false;
    }
  },
  methods: {
    async getProducts() {
      try {
        const response = await fetch(import.meta.env.VITE_API_BASE_URL + "/product/", {
          method: "GET"
        });
        const data = await response.json();

        const crate = JSON.parse(localStorage.getItem("crate")) || { count: 0, products: [] };
        const productIdsInCart = new Set(crate.products || []);

        this.products = data.map(product => ({
          ...product,
          added: productIdsInCart.has(product.id)
        }));
      } catch (err) {
        console.error("Ошибка загрузки товаров:", err);
      }
    },

    addToCrate(product_id) {
      if (!this.isAuthorized) return;

      if (this.cartedProducts.includes(product_id)) return;

      let crate = JSON.parse(localStorage.getItem('crate')) || { count: 0, products: [] };
      crate.products.push(product_id);
      crate.count = crate.products.length;

      localStorage.setItem('crate', JSON.stringify(crate));
      this.cartedProducts.push(product_id);

      // Обновляем состояние в списке
      const product = this.products.find(p => p.id === product_id);
      if (product) product.added = true;
    },

    async createProduct() {
      const { name, description, price, image } = this.newProduct;

      if (!name || !description || !price || !image) {
        this.submitError = "Все поля обязательны";
        return;
      }

      if (isNaN(Number(price)) || Number(price) <= 0) {
        this.submitError = "Цена должна быть положительным числом";
        return;
      }

      this.submitting = true;
      this.submitError = null;
      this.submitSuccess = false;

      const formData = new FormData();
      formData.append('name', name.trim());
      formData.append('description', description.trim());
      formData.append('price', Number(price));
      formData.append('image', image); // image — это File объект

      try {
        let token = localStorage.getItem('access_token')
        const response = await fetch(import.meta.env.VITE_API_BASE_URL + "/product/", {
          headers: {
            'Authorization': `Bearer ${token}`
          },
          method: "POST",
          body: formData
          // ⚠️ Не указываем Content-Type — браузер сам поставит boundary
        });

        if (!response.ok) throw new Error("Ошибка при создании товара");

        await this.getProducts();
        this.newProduct = { name: '', description: '', price: null, image: null };
        this.submitSuccess = true;
        setTimeout(() => this.submitSuccess = false, 3000);
      } catch (err) {
        this.submitError = "Не удалось добавить товар";
        console.error(err);
      } finally {
        this.submitting = false;
      }
    },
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
              <img :src="item.image" :alt="item.name" />
            </div>
            <div class="card-body">
              <h5 class="card-title">{{ item.name }}</h5>
              <p class="card-text">{{ item.description }}</p>
              <div class="d-flex justify-content-between align-items-center">
                <span class="price">{{ item.price }} ₽</span>
                <div v-if="isAuthorized">
                  <button v-if="!item.added" class="btn btn-sm btn-outline-neon" @click="addToCrate(item.id)">
                    В корзину
                  </button>
                  <button v-else class="btn btn-sm btn-outline-neon" disabled>
                    Добавлено
                  </button>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Форма для staff -->
      <div v-if="is_staff" class="mt-5 pt-4 border-top" style="border-color: var(--border);">
        <h3 class="mb-4" style="color: var(--neon);">Добавить новый товар</h3>

        <div v-if="submitSuccess" class="alert"
          style="background: rgba(0, 243, 255, 0.1); border: 1px solid var(--neon); color: var(--neon); padding: 0.75rem; border-radius: 8px;">
          Товар успешно добавлен!
        </div>

        <div v-if="submitError" class="alert"
          style="background: rgba(255, 0, 85, 0.1); border: 1px solid var(--neon-red); color: var(--neon-red); padding: 0.75rem; border-radius: 8px;">
          {{ submitError }}
        </div>

        <form @submit.prevent="createProduct" class="row g-3">
          <div class="col-md-6">
            <label class="form-label" style="color: var(--neon);">Название</label>
            <input v-model="newProduct.name" type="text" class="form-control" placeholder="Название товара"
              :disabled="submitting" />
          </div>
          <div class="col-md-6">
            <label class="form-label" style="color: var(--neon);">Цена (₽)</label>
            <input v-model="newProduct.price" type="number" class="form-control" placeholder="Цена" min="0" step="0.01"
              :disabled="submitting" />
          </div>
          <div class="col-12">
            <label class="form-label" style="color: var(--neon);">Описание</label>
            <textarea v-model="newProduct.description" class="form-control" rows="3" placeholder="Описание товара"
              :disabled="submitting"></textarea>
          </div>
          <div class="col-12">
            <label class="form-label" style="color: var(--neon);">Изображение</label>
            <input type="file" class="form-control" accept="image/*" :disabled="submitting"
              @change="e => newProduct.image = e.target.files[0]" />
            <div v-if="newProduct.image" class="mt-1" style="font-size: 0.85rem; color: #aaa;">
              Выбрано: {{ newProduct.image.name }}
            </div>
          </div>
          <div class="col-12">
            <button type="submit" class="btn btn-outline-neon" :disabled="submitting">
              {{ submitting ? 'Создание...' : 'Добавить товар' }}
            </button>
          </div>
        </form>
      </div>
    </div>
  </section>
</template>

<style scoped>
.form-control {
  background: rgba(30, 30, 46, 0.7);
  border: 1px solid var(--border);
  color: var(--text);
  border-radius: 10px;
}

.form-control::placeholder {
  color: #666;
}
</style>