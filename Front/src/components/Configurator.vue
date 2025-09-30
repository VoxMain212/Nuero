<!-- Configurator.vue -->
<script>
export default {
  data() {
    return {
      price: 0,
      errors: [],
      selections: {
        motherboard: null,
        cpu: null,
        gpu: null,
        ram: null,
        psu: null,
        case: null
      },
      components: {
        motherboards: [],
        cpus: [],
        gpus: [],
        rams: [],
        psus: [],
        cases: []
      },
      buildName: 'Моя сборка',
      saving: false
    };
  },
  async mounted() {
    await this.loadComponents();
  },
  methods: {
    async loadComponents() {
      const baseUrl = import.meta.env.VITE_API_BASE_URL;
      const endpoints = [
        'motherboards',
        'cpus',
        'gpus',
        'rams',
        'psus',
        'cases'
      ];

      try {
        const promises = endpoints.map(endpoint =>
          fetch(`${baseUrl}/components/${endpoint}/`)
            .then(res => {
              if (!res.ok) throw new Error(`Ошибка загрузки ${endpoint}`);
              return res.json();
            })
        );

        const [
          motherboards,
          cpus,
          gpus,
          rams,
          psus,
          cases
        ] = await Promise.all(promises);

        this.components.motherboards = motherboards;
        this.components.cpus = cpus;
        this.components.gpus = gpus;
        this.components.rams = rams;
        this.components.psus = psus;
        this.components.cases = cases;

        this.recalculate();
      } catch (err) {
        console.error('Ошибка загрузки компонентов:', err);
        alert('Не удалось загрузить компоненты. Проверьте подключение.');
      }
    },

    recalculate() {
      this.errors = [];
      let total = 0;

      for (const key in this.selections) {
        if (this.selections[key]) {
          total += parseFloat(this.selections[key].price);
        }
      }
      this.price = total;

      const mb = this.selections.motherboard;
      const cpu = this.selections.cpu;
      const ram = this.selections.ram;
      const pcCase = this.selections.case;
      const gpu = this.selections.gpu;

      // CPU ↔ Motherboard socket
      if (cpu && mb && cpu.socket !== mb.socket) {
        this.errors.push('Сокет процессора не совместим с материнской платой');
      }

      // RAM ↔ Motherboard type
      if (ram && mb && ram.type !== mb.ram_type) {
        this.errors.push('Тип оперативной памяти не совместим с материнской платой');
      }

      // GPU ↔ Case length
      if (gpu && pcCase && gpu.length_mm && pcCase.max_gpu_length_mm) {
        if (gpu.length_mm > pcCase.max_gpu_length_mm) {
          this.errors.push('Видеокарта не помещается в корпус');
        }
      }

      // Case ↔ Motherboard form factor
      if (mb && pcCase && mb.form_factor && pcCase.form_factor) {
        const compatible = this.isFormFactorCompatible(mb.form_factor, pcCase.form_factor);
        if (!compatible) {
          this.errors.push('Форм-фактор материнской платы не поддерживается корпусом');
        }
      }
    },

    isFormFactorCompatible(mbFF, caseFF) {
      const map = {
        'ATX': ['ATX'],
        'mATX': ['ATX', 'mATX'],
        'ITX': ['ATX', 'mATX', 'ITX']
      };
      return map[mbFF]?.includes(caseFF) || false;
    },

    async saveBuild() {
      if (this.errors.length > 0) {
        alert('Исправьте ошибки совместимости перед сохранением');
        return;
      }

      this.saving = true;
      const token = localStorage.getItem('access_token');
      const baseUrl = import.meta.env.VITE_API_BASE_URL;

      const payload = {
        name: this.buildName,
        motherboard: this.selections.motherboard?.id || null,
        cpu: this.selections.cpu?.id || null,
        gpu: this.selections.gpu?.id || null,
        ram: this.selections.ram?.id || null,
        psu: this.selections.psu?.id || null,
        case: this.selections.case?.id || null,
        total_price: this.price,
      };

      try {
        const response = await fetch(`${baseUrl}/components/builds/`, {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${token}`
          },
          body: JSON.stringify(payload)
        });

        if (!response.ok) {
          const errorData = await response.json().catch(() => ({}));
          const msg = errorData.detail || 'Не удалось сохранить сборку';
          throw new Error(msg);
        }

        alert('Сборка успешно сохранена!');
        this.buildName = 'Моя сборка';
      } catch (err) {
        console.error('Ошибка сохранения:', err);
        alert(`Ошибка: ${err.message}`);
      } finally {
        this.saving = false;
      }
    },

    resetSelections() {
      this.selections = {
        motherboard: null,
        cpu: null,
        gpu: null,
        ram: null,
        psu: null,
        case: null
      };
      this.buildName = 'Моя сборка';
      this.recalculate();
    }
  },
  watch: {
    selections: {
      handler() {
        this.recalculate();
      },
      deep: true
    }
  }
};
</script>

<template>
  <div id="config" class="py-5">
    <div class="container">
      <h2 class="section-title">Собери свой ПК</h2>
      <div class="config-box">
        <div class="price-display">Итого: <span>{{ price.toFixed(2) }} ₽</span></div>

        <div class="mb-3">
          <label class="form-label">Название сборки</label>
          <input
            v-model="buildName"
            type="text"
            class="form-control"
            :class="{ 'bg-dark text-light border-secondary': true }"
            placeholder="Например: Игровой ПК 2025"
          />
        </div>

        <div class="row g-3">
          <!-- Motherboard -->
          <div class="col-md-6">
            <label class="form-label">Материнская плата</label>
            <select
              class="form-select"
              v-model="selections.motherboard"
              @change="recalculate"
            >
              <option value="">— Выберите —</option>
              <option
                v-for="item in components.motherboards"
                :value="item"
                :key="item.id"
              >
                {{ item.title }} ({{ item.price }} ₽)
              </option>
            </select>
          </div>

          <!-- CPU -->
          <div class="col-md-6">
            <label class="form-label">Процессор</label>
            <select
              class="form-select"
              v-model="selections.cpu"
              @change="recalculate"
            >
              <option value="">— Выберите —</option>
              <option
                v-for="item in components.cpus"
                :value="item"
                :key="item.id"
              >
                {{ item.title }} ({{ item.price }} ₽)
              </option>
            </select>
          </div>

          <!-- GPU -->
          <div class="col-md-6">
            <label class="form-label">Видеокарта</label>
            <select
              class="form-select"
              v-model="selections.gpu"
              @change="recalculate"
            >
              <option value="">— Выберите —</option>
              <option
                v-for="item in components.gpus"
                :value="item"
                :key="item.id"
              >
                {{ item.title }} ({{ item.price }} ₽)
              </option>
            </select>
          </div>

          <!-- RAM -->
          <div class="col-md-6">
            <label class="form-label">Оперативная память</label>
            <select
              class="form-select"
              v-model="selections.ram"
              @change="recalculate"
            >
              <option value="">— Выберите —</option>
              <option
                v-for="item in components.rams"
                :value="item"
                :key="item.id"
              >
                {{ item.title }} ({{ item.price }} ₽)
              </option>
            </select>
          </div>

          <!-- PSU -->
          <div class="col-md-6">
            <label class="form-label">Блок питания</label>
            <select
              class="form-select"
              v-model="selections.psu"
              @change="recalculate"
            >
              <option value="">— Выберите —</option>
              <option
                v-for="item in components.psus"
                :value="item"
                :key="item.id"
              >
                {{ item.title }} ({{ item.price }} ₽)
              </option>
            </select>
          </div>

          <!-- Case -->
          <div class="col-md-6">
            <label class="form-label">Корпус</label>
            <select
              class="form-select"
              v-model="selections.case"
              @change="recalculate"
            >
              <option value="">— Выберите —</option>
              <option
                v-for="item in components.cases"
                :value="item"
                :key="item.id"
              >
                {{ item.title }} ({{ item.price }} ₽)
              </option>
            </select>
          </div>
        </div>

        <!-- Errors -->
        <div v-if="errors.length" class="alert alert-neon mt-4">
          <ul class="mb-0">
            <li v-for="(err, idx) in errors" :key="idx">{{ err }}</li>
          </ul>
        </div>

        <!-- Actions -->
        <div class="d-flex gap-3 mt-4 justify-content-center">
          <button
            class="btn btn-outline-neon"
            @click="resetSelections"
          >
            Сбросить
          </button>
          <button
            class="btn btn-glow"
            :disabled="saving || price === 0"
            @click="saveBuild"
          >
            {{ saving ? 'Сохранение...' : 'Сохранить сборку' }}
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.form-control {
  background: rgba(30, 30, 46, 0.7);
  border: 1px solid var(--border);
  color: var(--text);
  border-radius: 10px;
}
</style>