<script>
import Products from './components/Products.vue';
import Configurator from './components/Configurator.vue';
import Faqs from './components/Faqs.vue';
import Map from './components/Map.vue';
import Contact from './components/Contact.vue';
import AuthModal from './components/AuthModal.vue';
import ProfileModal from './components/ProfileModal.vue';

export default {
  components: {
    Products,
    Configurator,
    Faqs,
    Map,
    Contact,
    AuthModal,
    ProfileModal
  },
  data() {
    return {
      // Используем 'user_profile' везде для согласованности
      isAuthorized: !!localStorage.getItem('access_token'),
      isAuthModalOpen: false,
      isProfileModalOpen: false,
      user: JSON.parse(localStorage.getItem('user_profile') || '{}'),
    }
  },
  async mounted() {
    if (this.isAuthorized) {
      await this.refreshTokenAndProfile();
    }
  },
  methods: {
    /**
     * Обновляет access_token и загружает профиль пользователя
     */
    async refreshTokenAndProfile() {
      const refreshToken = localStorage.getItem('refresh_token');
      if (!refreshToken) {
        this.handleLogout();
        return;
      }

      try {
        // Обновляем токен
        const tokenRes = await fetch(import.meta.env.VITE_API_BASE_URL + "/token/refresh/", {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ refresh: refreshToken })
        });
        const tokenData = await tokenRes.json();

        if (!tokenRes.ok) throw new Error('Токен недействителен');

        localStorage.setItem('access_token', tokenData.access);

        // Загружаем профиль
        const profileRes = await fetch(import.meta.env.VITE_API_BASE_URL + '/profile/', {
          headers: { 'Authorization': `Bearer ${tokenData.access}` }
        });
        const userProfile = await profileRes.json();
        localStorage.setItem('user_profile', JSON.stringify(userProfile));
        this.user = userProfile;
      } catch (err) {
        console.warn('Сессия истекла:', err);
        this.handleLogout();
      }
    },
    openModal() {
      this.isAuthModalOpen = true;
    },
    closeModal() {
      this.isAuthModalOpen = false;
    },
    handleAuthenticated() {
      this.isAuthorized = true;
      // После входа сразу загружаем профиль
      this.loadUserProfile();
    },
    async loadUserProfile() {
      const token = localStorage.getItem('access_token');
      const profileRes = await fetch(import.meta.env.VITE_API_BASE_URL + '/profile/', {
        headers: { 'Authorization': `Bearer ${token}` }
      });
      const userProfile = await profileRes.json();
      localStorage.setItem('user_profile', JSON.stringify(userProfile));
      this.user = userProfile;
    },
    openProfile() {
      this.isProfileModalOpen = true;
    },
    closeProfile() {
      this.isProfileModalOpen = false;
    },
    handleLogout() {
      localStorage.removeItem('access_token');
      localStorage.removeItem('refresh_token');
      localStorage.removeItem('user_profile');
      this.isAuthorized = false;
      this.user = {};
    },
  }
}
</script>

<template>

  <nav class="navbar navbar-expand-lg">
    <div class="container">
      <a class="navbar-brand" href="#">
        <i class="fas fa-brain me-2"></i>NEURON
      </a>
      <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navMenu">
        <span class="navbar-toggler-icon"></span>
      </button>
      <div class="collapse navbar-collapse justify-content-end" id="navMenu">
        <ul class="navbar-nav">
          <li class="nav-item"><a class="nav-link" href="#hero">Главная</a></li>
          <li class="nav-item"><a class="nav-link" href="#products">Продукты</a></li>
          <li class="nav-item"><a class="nav-link" href="#config">Сборка ПК</a></li>
          <li class="nav-item"><a class="nav-link" href="#faq">FAQ</a></li>
          <li class="nav-item"><a class="nav-link" href="#map-section">Самовывоз</a></li>
          <li class="nav-item"><a class="nav-link" href="#contact">Контакты</a></li>
          <li class="nav-item" v-if="!isAuthorized"><button class="nav-link" @click="openModal">Войти</button></li>
          <li class='nav-item' v-else><button class="nav-link" @click="openProfile">
              <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none">
                <!-- Контур головы (силуэт) -->
                <path
                  d="M12 12C14.7614 12 17 9.76142 17 7C17 4.23858 14.7614 2 12 2C9.23858 2 7 4.23858 7 7C7 9.76142 9.23858 12 12 12Z"
                  stroke="currentColor" stroke-width="1.5" stroke-linecap="round" />
                <!-- Глаза (цифровые, с бликом) -->
                <circle cx="9.5" cy="6.5" r="0.8" fill="currentColor" opacity="0.7" />
                <circle cx="14.5" cy="6.5" r="0.8" fill="currentColor" opacity="0.7" />
                <!-- Блик в глазах (неоновый акцент) -->
                <circle cx="9.2" cy="6.2" r="0.3" fill="var(--neon)" />
                <circle cx="14.2" cy="6.2" r="0.3" fill="var(--neon)" />
                <!-- Шея / корпус (технологичный прямоугольник) -->
                <rect x="8.5" y="14" width="7" height="6" rx="1" stroke="currentColor" stroke-width="1.5" fill="none" />
                <!-- Неоновая линия связи (снизу) -->
                <line x1="12" y1="20" x2="12" y2="22" stroke="var(--neon)" stroke-width="1.5" stroke-dasharray="2,2" />
              </svg>
            </button></li>
        </ul>
      </div>
    </div>
  </nav>

  <!-- Hero -->
  <section id="hero" class="py-5">
    <div class="container text-center">
      <h1 class="display-3 fw-bold glitch-text" data-text="Технологии будущего — уже сегодня">Технологии будущего — уже
        сегодня</h1>
      <p class="lead mt-3">Высокопроизводительная техника для геймеров, разработчиков и креаторов.</p>
      <a href="#products" class="btn btn-glow mt-4">Смотреть товары</a>
    </div>
  </section>

  <!-- Products -->
  <Products />

  <!-- Конфигуратор -->
  <Configurator v-if="isAuthorized" />

  <!-- FAQ -->
  <Faqs />

  <!-- Карта -->
  <Map />

  <!-- Contact -->
  <Contact />

  <AuthModal :is-open="isAuthModalOpen" @close="closeModal" @authenticated="handleAuthenticated" />

  <ProfileModal :is-open="isProfileModalOpen" :user="user" @close="closeProfile" @logout="handleLogout" />
</template>