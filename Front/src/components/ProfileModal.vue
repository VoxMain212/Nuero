<!-- src/components/ProfileModal.vue -->
<template>
  <div v-if="isOpen" class="modal-overlay" @click="closeModal">
    <div class="profile-modal" @click.stop>
      <button class="close-btn" @click="closeModal">&times;</button>

      <h2 class="modal-title">Профиль</h2>

      <!-- Вкладки -->
      <div class="tabs">
        <button :class="{ active: activeTab === 'profile' }" @click="activeTab = 'profile'" class="tab-btn">
          <i class="fas fa-user me-1"></i> Профиль
        </button>
        <button :class="{ active: activeTab === 'cart' }" @click="activeTab = 'cart'" class="tab-btn">
          <i class="fas fa-shopping-cart me-1"></i> Корзина
        </button>
        <button :class="{ active: activeTab === 'builds' }" @click="activeTab = 'builds'" class="tab-btn">
          <i class="fas fa-microchip me-1"></i> Сборки
        </button>
      </div>

      <!-- Содержимое вкладок -->
      <div class="tab-content">
        <!-- Профиль -->
        <div v-if="activeTab === 'profile'">
          <div class="user-info">
            <div class="user-avatar">
              <i class="fas fa-user-circle"></i>
            </div>
            <p><strong>Имя:</strong> {{ user.first_name || '—' }}</p>
            <p><strong>Email:</strong> {{ user.email || '—' }}</p>
            <p><strong>Роль:</strong> {{ user.is_staff ? 'Сотрудник' : 'Покупатель' }}</p>
            <button @click="logout" class="btn btn-outline-neon mt-3">
              Выйти
            </button>
          </div>
        </div>

        <!-- Корзина -->
        <div v-if="activeTab === 'cart'">
          <div v-if="cartItems.length === 0" class="empty-state">
            <i class="fas fa-shopping-bag fa-2x mb-2"></i>
            <p>Корзина пуста</p>
          </div>
          <div v-else>
            <div v-for="item in cartItems" :key="item.id" class="cart-item">
              <img :src="item.image" :alt="item.name" class="cart-item-img" />
              <div class="cart-item-info">
                <h6>{{ item.name }}</h6>
                <p class="price">{{ item.price }} ₽</p>
              </div>
              <button class="btn-remove" @click="removeFromCart(item.id)">
                <i class="fas fa-trash"></i>
              </button>
            </div>
            <div class="cart-total">
              <strong>Итого: {{ totalCartPrice }} ₽</strong>
            </div>
            <button class="btn btn-glow w-100 mt-3">Оформить заказ</button>
          </div>
        </div>

        <!-- Сборки -->
        <div v-if="activeTab === 'builds'">
          <div v-if="builds.length === 0" class="empty-state">
            <i class="fas fa-microchip fa-2x mb-2"></i>
            <p>У вас нет сохранённых сборок</p>
          </div>
          <div v-else>
            <div v-for="build in builds" :key="build.id" class="build-card">
              <h6>{{ build.name || `Сборка #${build.id}` }}</h6>
              <p class="build-price">Цена: {{ build.total_price }} ₽</p>
              <div class="build-components">
                <div v-for="(comp, type) in build.components" :key="type" class="component-item">
                  <small v-if="comp">{{ $tComponentType(type) }}:</small>
                  <span v-if="comp">{{ comp.title }} - {{ comp.price }} руб</span>
                </div>
              </div>
              <button class="btn-remove" @click="removeBuild(build.id)">
                <i class="fas fa-trash"></i>
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'ProfileModal',
  props: {
    isOpen: Boolean,
    user: Object,
  },
  mounted() {
    console.log(this.user)
  },
  emits: ['close', 'logout'],
  data() {
    return {
      activeTab: 'profile',
      cartItems: [],
      builds: [],
    };
  },
  computed: {
    totalCartPrice() {
      return this.cartItems.reduce((sum, item) => sum + (Number(item.price) || 0), 0);
    },
  },
  methods: {
    closeModal() {
      this.$emit('close');
    },
    logout() {
      localStorage.removeItem('access_token');
      localStorage.removeItem('refresh_token');
      localStorage.removeItem('user');
      this.$emit('logout');
      this.closeModal();
    },
    async fetchCart() {
      let crate = JSON.parse(localStorage.getItem('crate'))
      console.log(crate)
      if (crate) {
        let products = crate.products
        const token = localStorage.getItem('access_token');

        let cartItems = []
        for (let product of products) {

          const res = await fetch(import.meta.env.VITE_API_BASE_URL + `/product/${product}/`, {
            headers: {
              'Authorization': `Bearer ${token}`,
              'Content-Type': 'applaication/json'
            },
            method: 'GET',

          });
          cartItems.push(await res.json())
        }
        this.cartItems = cartItems
        console.log(this.cartItems)
      }
    },
    async fetchBuilds() {
      try {
        const token = localStorage.getItem('access_token');
        const res = await fetch(import.meta.env.VITE_API_BASE_URL + '/components/builds/', {
          headers: { Authorization: `Bearer ${token}` },
        });
        let data = await res.json()
        this.builds = data || [];
        console.log(this.builds[0])
      } catch (err) {
        console.error('Ошибка загрузки сборок:', err);
        this.builds = [];
      }
    },
    removeFromCart(id) {
      let crate = JSON.parse(localStorage.getItem('crate'))
      let new_products = crate.products.filter(element => element !== id)

      crate.products = new_products
      localStorage.setItem('crate', JSON.stringify(crate))
      this.fetchCart()
    },
    async removeBuild(id) {
      const token = localStorage.getItem('access_token');
      let responce = await fetch(import.meta.env.VITE_API_BASE_URL + `/components/builds/${id}/`,
        {
          method: 'DELETE',
          headers: { Authorization: `Bearer ${token}` },
        }
      )
      this.builds = this.builds.filter(element => element.id !== id)
    },
    $tComponentType(type) {
      const map = {
        cpu: 'Процессор',
        gpu: 'Видеокарта',
        motherboard: 'Мат. плата',
        ram: 'Оперативная память',
        storage: 'Накопитель',
        psu: 'Блок питания',
        case: 'Корпус',
      };
      return map[type] || type;
    },
  },
  watch: {
    isOpen(newVal) {
      if (newVal) {
        this.activeTab = 'profile';
        this.fetchCart();
        this.fetchBuilds();
      }
    },
  },
};
</script>

<style scoped>
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: rgba(10, 10, 15, 0.9);
  backdrop-filter: blur(5px);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 10000;
}

.profile-modal {
  background: var(--card-bg);
  border: 1px solid var(--border);
  border-radius: 16px;
  padding: 2rem;
  width: 90%;
  max-width: 600px;
  max-height: 90vh;
  overflow-y: auto;
  position: relative;
}

.close-btn {
  position: absolute;
  top: 1rem;
  right: 1rem;
  background: none;
  border: none;
  color: var(--text);
  font-size: 1.8rem;
  cursor: pointer;
  transition: color 0.3s;
}

.close-btn:hover {
  color: var(--neon-red);
}

.modal-title {
  text-align: center;
  color: white;
  margin-bottom: 1.5rem;
  font-size: 1.8rem;
}

/* Tabs */
.tabs {
  display: flex;
  gap: 8px;
  margin-bottom: 1.5rem;
  border-bottom: 1px solid var(--border);
  padding-bottom: 0.5rem;
}

.tab-btn {
  background: transparent;
  border: 1px solid var(--border);
  color: var(--text);
  padding: 0.5rem 1rem;
  border-radius: 8px;
  cursor: pointer;
  transition: all 0.3s;
}

.tab-btn:hover {
  border-color: var(--neon);
}

.tab-btn.active {
  background: rgba(0, 243, 255, 0.1);
  border-color: var(--neon);
  color: var(--neon);
}

/* User Info */
.user-info {
  text-align: center;
}

.user-avatar {
  font-size: 3rem;
  color: var(--neon);
  margin-bottom: 1rem;
}

.user-info p {
  margin: 0.5rem 0;
  color: #ccc;
}

/* Cart */
.cart-item {
  display: flex;
  align-items: center;
  padding: 12px 0;
  border-bottom: 1px solid var(--border);
}

.cart-item-img {
  width: 60px;
  height: 60px;
  object-fit: cover;
  border-radius: 6px;
  margin-right: 12px;
}

.cart-item-info {
  flex: 1;
}

.cart-item-info h6 {
  font-size: 1rem;
  color: white;
  margin: 0;
}

.price {
  color: var(--neon);
  font-weight: 600;
  margin: 0;
}

.btn-remove {
  background: none;
  border: none;
  color: var(--neon-red);
  cursor: pointer;
  font-size: 1.1rem;
}

.cart-total {
  text-align: right;
  margin: 1rem 0;
  font-size: 1.2rem;
  color: white;
}

/* Builds */
.build-card {
  background: rgba(30, 30, 46, 0.5);
  border-radius: 10px;
  padding: 1rem;
  margin-bottom: 1rem;
  border: 1px solid var(--border);
}

.build-price {
  color: var(--neon);
  font-weight: 600;
  margin: 0.3rem 0;
}

.build-components {
  margin: 0.8rem 0;
}

.component-item {
  display: flex;
  justify-content: space-between;
  font-size: 0.85rem;
  color: #aaa;
  margin: 0.2rem 0;
}

.component-item span {
  color: white;
  text-align: right;
}

/* Empty state */
.empty-state {
  text-align: center;
  padding: 2rem 0;
  color: #666;
}

.empty-state i {
  color: var(--neon);
  opacity: 0.5;
}

/* Кнопки */
.btn-glow {
  background: transparent;
  color: var(--neon);
  border: 1px solid var(--neon);
  padding: 12px;
  font-weight: 600;
  border-radius: 30px;
  transition: all 0.3s;
  box-shadow: 0 0 15px rgba(0, 243, 255, 0.5);
}

.btn-glow:hover {
  background: rgba(0, 243, 255, 0.1);
  transform: translateY(-2px);
  box-shadow: 0 0 25px var(--neon);
}

.btn-outline-neon {
  color: var(--neon);
  border-color: var(--neon);
}

.btn-outline-neon:hover {
  background: rgba(0, 243, 255, 0.1);
}
</style>