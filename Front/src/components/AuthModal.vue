<!-- src/components/AuthModal.vue -->
<template>
  <div v-if="isOpen" class="modal-overlay" @click="closeModal">
    <div class="auth-modal" @click.stop>
      <button class="close-btn" @click="closeModal">&times;</button>

      <h2 class="modal-title">
        {{ isLogin ? 'Вход' : 'Регистрация' }}
      </h2>

      <form @submit.prevent="handleSubmit">
        <!-- Имя (только при регистрации) -->
        <div v-if="!isLogin" class="form-group">
          <label class="form-label">Имя</label>
          <input
            v-model="formData.name"
            type="text"
            class="form-control"
            placeholder="Ваше имя"
            required
          />
        </div>

        <!-- Email -->
        <div class="form-group">
          <label class="form-label">Email</label>
          <input
            v-model="formData.email"
            type="email"
            class="form-control"
            placeholder="example@neuron.tech"
            required
          />
        </div>

        <!-- Пароль -->
        <div class="form-group">
          <label class="form-label">Пароль</label>
          <input
            v-model="formData.password"
            type="password"
            class="form-control"
            placeholder="••••••••"
            required
            minlength="8"
          />
        </div>

        <!-- Ошибка -->
        <div v-if="error" class="alert-neon">
          {{ error }}
        </div>

        <!-- Кнопка отправки -->
        <button type="submit" class="btn btn-glow w-100 mt-3">
          {{ isLogin ? 'Войти' : 'Зарегистрироваться' }}
        </button>
      </form>

      <!-- Переключатель -->
      <div class="text-center mt-4">
        <button
          @click="toggleMode"
          class="btn btn-link"
          style="color: var(--neon); text-decoration: none"
        >
          {{ isLogin ? 'Нет аккаунта? Зарегистрироваться' : 'Уже есть аккаунт? Войти' }}
        </button>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'AuthModal',
  props: { isOpen: Boolean },
  emits: ['close', 'authenticated'],
  data() {
    return {
      isLogin: true,
      formData: { name: '', email: '', password: '' },
      error: null,
    };
  },
  methods: {
    closeModal() {
      this.$emit('close');
    },
    toggleMode() {
      this.isLogin = !this.isLogin;
      this.error = null;
      this.formData = { name: '', email: '', password: '' };
    },
    async handleSubmit() {
      this.error = null;
      const url = this.isLogin ? '/login/' : '/register/';
      const baseUrl = import.meta.env.VITE_API_BASE_URL;

      try {
        const payload = this.isLogin
          ? { username: this.formData.email, password: this.formData.password }
          : { email: this.formData.email, password: this.formData.password, first_name: this.formData.name };

        const response = await fetch(baseUrl + url, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(payload)
        });

        const data = await response.json();

        if (!response.ok) {
          throw new Error(data.detail || 'Ошибка авторизации');
        }

        // Сохраняем данные
        localStorage.setItem('access_token', data.access);
        localStorage.setItem('refresh_token', data.refresh);
        localStorage.setItem('user_profile', JSON.stringify(data.user || { email: this.formData.email }));

        this.$emit('authenticated');
        this.closeModal();
      } catch (err) {
        this.error = err.message;
      }
    }
  }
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

.auth-modal {
  background: var(--card-bg);
  border: 1px solid var(--border);
  border-radius: 16px;
  padding: 2rem;
  width: 90%;
  max-width: 450px;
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

.form-group {
  margin-bottom: 1.2rem;
}

.form-label {
  display: block;
  margin-bottom: 0.5rem;
  color: var(--neon);
  font-weight: 600;
}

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
</style>