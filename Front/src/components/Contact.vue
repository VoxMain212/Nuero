<script>
export default {
    data() {
        return {
            name: '',
            email: '',
            content: ''
        }
    },
    methods: {
        async sendContact() {
            if (!this.name || !this.email || !this.content) return;

            const formData = new FormData();
            formData.append('name', this.name);
            formData.append('email', this.email);
            formData.append('content', this.content);

            try {
                const response = await fetch(import.meta.env.VITE_API_BASE_URL + "/contact/", {
                    method: "POST",
                    body: formData
                });
                const data = await response.json();
                console.log('Сообщение отправлено:', data);
                // Сброс формы
                this.name = '';
                this.email = '';
                this.content = '';
                alert('Сообщение отправлено!');
            } catch (err) {
                alert('Ошибка отправки');
                console.error(err);
            }
        }
    }
}
</script>

<template>
    <section id="contact" class="py-5">
  <div class="container">
    <h2 class="section-title">Связаться с нами</h2>
    <form class="contact-form">
      <div class="row">
        <div class="col-md-6 mb-3">
          <input type="text" v-model="name" class="form-control" placeholder="Ваше имя" required>
        </div>
        <div class="col-md-6 mb-3">
          <input type="email" class="form-control" v-model="email" placeholder="Email" required>
        </div>
      </div>
      <div class="mb-3">
        <textarea class="form-control" rows="4" v-model="content" placeholder="Сообщение" required></textarea>
      </div>
      <button @click="sendContact" type="button" class="btn btn-glow">Отправить</button>
    </form>
  </div>
</section>
</template>