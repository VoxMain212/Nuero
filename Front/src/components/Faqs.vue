<script>
export default {
  data() {
    return {
      faqs: [],
      // Пример: замени на реальный способ получения is_staff
      is_staff: true, // ← например, из localStorage, store или props
      newFaq: {
        query: '',
        answer: ''
      },
      submitting: false,
      submitError: null,
      submitSuccess: false
    }
  },
  async mounted() {
    let user_profile = JSON.parse(localStorage.getItem('user_profile'))
    if (user_profile) {
      this.is_staff = user_profile.is_staff_member
    }
    // Пример: загрузка is_staff (если нужно)
    // this.is_staff = JSON.parse(localStorage.getItem('user'))?.is_staff || false;

    await this.load_faqs();
  },
  methods: {
    async load_faqs() {
      let response = await fetch(import.meta.env.VITE_API_BASE_URL + "/faqs/", {
        method: "GET",
      });
      let data = await response.json();
      this.faqs = data;
    },

    async createFaq() {
      if (!this.newFaq.query.trim() || !this.newFaq.answer.trim()) {
        this.submitError = "Оба поля обязательны";
        return;
      }

      this.submitting = true;
      this.submitError = null;
      this.submitSuccess = false;

      try {
        let token = localStorage.getItem('access_token')
        const response = await fetch(import.meta.env.VITE_API_BASE_URL + "/faqs/", {
          method: "POST",
          headers: {
            'Authorization': `Bearer ${token}`,
            "Content-Type": "application/json"
          },
          body: JSON.stringify(this.newFaq)
        });

        if (!response.ok) throw new Error("Ошибка при создании");

        // Обновляем список
        await this.load_faqs();
        // Сбрасываем форму
        this.newFaq = { query: "", answer: "" };
        this.submitSuccess = true;
        setTimeout(() => this.submitSuccess = false, 3000);
      } catch (err) {
        this.submitError = "Не удалось добавить вопрос";
        console.error(err);
      } finally {
        this.submitting = false;
      }
    }
  }
}
</script>

<template>
  <section id="faq" class="py-5">
    <div class="container">
      <h2 class="section-title">Часто задаваемые вопросы</h2>
      <div class="accordion" id="faqAccordion">
        <div class="accordion-item" v-for="(q, i) in faqs" :key="i">
          <h2 class="accordion-header">
            <button class="accordion-button collapsed" type="button" data-bs-toggle="collapse" :data-bs-target="'#faq-' + i">
              {{ q.query }}
            </button>
          </h2>
          <div :id="'faq-' + i" class="accordion-collapse collapse">
            <div class="accordion-body">{{ q.answer }}</div>
          </div>
        </div>
      </div>

      <!-- Форма для staff -->
      <div v-if="is_staff" class="mt-5 pt-4 border-top" style="border-color: var(--border);">
        <h3 class="mb-4" style="color: var(--neon);">Добавить новый вопрос</h3>

        <div v-if="submitSuccess" class="alert alert-success" style="background: rgba(0, 243, 255, 0.1); border: 1px solid var(--neon); color: var(--neon);">
          Вопрос успешно добавлен!
        </div>

        <div v-if="submitError" class="alert alert-danger" style="background: rgba(255, 0, 85, 0.1); border: 1px solid var(--neon-red); color: var(--neon-red);">
          {{ submitError }}
        </div>

        <form @submit.prevent="createFaq">
          <div class="mb-3">
            <label class="form-label" style="color: var(--neon);">Вопрос</label>
            <input
              v-model="newFaq.query"
              type="text"
              class="form-control"
              placeholder="Введите вопрос..."
              :disabled="submitting"
            />
          </div>
          <div class="mb-3">
            <label class="form-label" style="color: var(--neon);">Ответ</label>
            <textarea
              v-model="newFaq.answer"
              class="form-control"
              rows="4"
              placeholder="Введите ответ..."
              :disabled="submitting"
            ></textarea>
          </div>
          <button
            type="submit"
            class="btn btn-outline-neon"
            :disabled="submitting"
          >
            {{ submitting ? 'Отправка...' : 'Добавить вопрос' }}
          </button>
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