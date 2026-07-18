import { defineStore } from 'pinia'
import { ref } from 'vue'

export const useAppStore = defineStore('app', () => {
  const activeTab = ref('dashboard')
  const toasts = ref<Array<{ id: number; message: string; type: string }>>([])
  let toastId = 0

  function setTab(tab: string) {
    activeTab.value = tab
  }

  function showToast(message: string, type: string = 'info') {
    const id = ++toastId
    toasts.value.push({ id, message, type })
    setTimeout(() => {
      toasts.value = toasts.value.filter(t => t.id !== id)
    }, 3000)
  }

  return { activeTab, toasts, setTab, showToast }
})
