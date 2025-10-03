<script>
export default {
  data() {
    return {
      faqs: [],
      is_staff: false,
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
    const userJson = localStorage.getItem('user_profile');
    if (userJson) {
      this.is_staff = JSON.parse(userJson).is_staff_member || false;
    }
    await this.load_faqs();
  },
  methods: {
    async load_faqs() {
      const response = await fetch(import.meta.env.VITE_API_BASE_URL + "/faqs/");
      this.faqs = await response.json();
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
        const token = localStorage.getItem('access_token');
        const response = await fetch(import.meta.env.VITE_API_BASE_URL + "/faqs/", {
          method: "POST",
          headers: {
            'Authorization': `Bearer ${token}`,
            "Content-Type": "application/json"
          },
          body: JSON.stringify(this.newFaq)
        });

        if (!response.ok) throw new Error("Ошибка при создании");

        await this.load_faqs();
        this.newFaq = { query: "", answer: "" };
        this.submitSuccess = true;
        setTimeout(() => this.submitSuccess = false, 3000);
      } catch (err) {
        this.submitError = err.message || "Не удалось добавить вопрос";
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

        <div v-if="submitSuccess" class="alert-success-neon">
          Вопрос успешно добавлен!
        </div>

        <div v-if="submitError" class="alert-neon">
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