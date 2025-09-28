<script>
export default {
    data() {
        return {
            faqs: []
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
            {{ q.q }}
          </button>
        </h2>
        <div :id="'faq-' + i" class="accordion-collapse collapse">
          <div class="accordion-body">{{ q.a }}</div>
        </div>
      </div>
    </div>
  </div>
</section>
</template>