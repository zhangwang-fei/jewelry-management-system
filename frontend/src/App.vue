<script setup lang="ts">
import { onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from './stores/auth'
import ToastContainer from './components/common/ToastContainer.vue'

const auth = useAuthStore()
const router = useRouter()

onMounted(() => {
  auth.loadFromStorage()
  if (!auth.isLoggedIn) {
    router.push('/login')
  }
})
</script>

<template>
  <ToastContainer />
  <router-view />
</template>
