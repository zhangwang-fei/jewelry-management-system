<script setup lang="ts">
import { ref, onMounted } from 'vue'

const props = defineProps<{
  label: string
  value: number
  unit: string
  color: string
  isCurrency?: boolean
}>()

const display = ref('0')

function animateValue(target: number, isFloat: boolean = false) {
  const duration = 1000
  const start = performance.now()
  const step = (now: number) => {
    const progress = Math.min((now - start) / duration, 1)
    const eased = 1 - Math.pow(1 - progress, 3)
    const current = isFloat ? (target * eased).toFixed(1) : Math.floor(target * eased)
    display.value = props.isCurrency ? current.toString() : current.toString()
    if (progress < 1) requestAnimationFrame(step)
  }
  requestAnimationFrame(step)
}

onMounted(() => {
  animateValue(props.value, !Number.isInteger(props.value))
})
</script>

<template>
  <div :class="['kpi-card', `kpi-${color}`]">
    <div class="kpi-label">{{ label }}</div>
    <div class="kpi-value">
      <span class="kpi-number">{{ isCurrency ? '¥' : '' }}{{ display }}</span>
      <span class="kpi-unit">{{ unit }}</span>
    </div>
  </div>
</template>

<style scoped>
.kpi-card {
  background: var(--bg-secondary);
  border: 1px solid var(--border-card);
  border-radius: var(--radius-lg);
  padding: 16px 20px;
  transition: all var(--tr);
}
.kpi-card:hover { border-color: var(--gold-border); }

.kpi-label { font-size: 11px; color: var(--text-muted); margin-bottom: 8px; }

.kpi-value { display: flex; align-items: baseline; gap: 6px; }
.kpi-number { font-size: 28px; font-weight: 700; }
.kpi-unit { font-size: 13px; color: var(--text-secondary); }

.kpi-gold .kpi-number { color: var(--gold); }
.kpi-success .kpi-number { color: var(--success); }
.kpi-info .kpi-number { color: var(--info); }
.kpi-danger .kpi-number { color: var(--danger); }
</style>
