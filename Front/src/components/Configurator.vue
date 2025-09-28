<script>
export default {
    data() {
        return {
            componentGroups: [],
            errors: []
        }
    }
}
</script>

<template>
    <div id="config" class="py-5">
  <div class="container">
    <h2 class="section-title">Собери свой ПК</h2>
    <div class="config-box">
      <div class="price-display">Итого: <span>{{ price }} ₽</span></div>

      <div class="row g-3">
        <div class="col-md-6" v-for="(group, key) in componentGroups" :key="key">
          <label class="form-label">{{ group.label }}</label>
          <select class="form-select" v-model="selections[key]" @change="recalculate">
            <option value="">— Выберите —</option>
            <option v-for="item in group.items" :value="item" :key="item.name">
              {{ item.name }} ({{ item.price }} ₽)
            </option>
          </select>
        </div>
      </div>

      <div v-if="errors.length" class="alert alert-neon mt-4">
        <ul class="mb-0">
          <li v-for="err in errors" :key="err">{{ err }}</li>
        </ul>
      </div>
    </div>
  </div>
</div>
</template>