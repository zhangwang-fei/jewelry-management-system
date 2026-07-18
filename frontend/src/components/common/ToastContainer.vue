<script setup lang="ts">
import { useAppStore } from '../../stores/app'
const app = useAppStore()
</script>

<template>
  <div class="toast-container">
    <div
      v-for="t in app.toasts"
      :key="t.id"
      :class="['toast', t.type]"
    >{{ t.message }}</div>
  </div>
</template>

<style scoped>
.toast-container {
  position: fixed;
  bottom: 24px;
  right: 24px;
  z-index: 9999;
  display: flex;
  flex-direction: column;
  gap: 8px;
}
.toast {
  padding: 10px 20px;
  border-radius: var(--radius);
  font-size: 13px;
  color: #fff;
  animation: slideUp 0.3s ease;
  box-shadow: var(--shadow-lg);
}
.toast.info { background: var(--info); }
.toast.success { background: var(--success); }
.toast.warning { background: var(--warning); color: #1a1a1a; }
.toast.error { background: var(--danger); }

@keyframes slideUp {
  from { opacity: 0; transform: translateY(10px); }
  to { opacity: 1; transform: translateY(0); }
}
</style>
