<script setup lang="ts">
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { login } from '../api/auth'
import { useAuthStore } from '../stores/auth'
import { useAppStore } from '../stores/app'

const router = useRouter()
const auth = useAuthStore()
const app = useAppStore()

const username = ref('manager1')
const password = ref('123456')
const loading = ref(false)
const error = ref('')

async function handleLogin() {
  error.value = ''
  loading.value = true
  try {
    const res = await login({ username: username.value, password: password.value })
    auth.setAuth(res.access_token, res.user)
    app.showToast(`欢迎回来，${res.user.name}`, 'success')
    router.push('/dashboard')
  } catch (e: any) {
    error.value = e.response?.data?.detail || '登录失败，请检查用户名密码'
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="login-page">
    <div class="login-card">
      <div class="login-header">
        <div class="login-logo">💎</div>
        <h1 class="login-title">珠宝通</h1>
        <p class="login-sub">珠宝零售连锁门店主动式管理系统</p>
      </div>

      <form @submit.prevent="handleLogin" class="login-form">
        <div class="form-group">
          <label>用户名</label>
          <input v-model="username" type="text" placeholder="请输入用户名" />
        </div>
        <div class="form-group">
          <label>密码</label>
          <input v-model="password" type="password" placeholder="请输入密码" />
        </div>

        <p v-if="error" class="login-error">{{ error }}</p>

        <button type="submit" class="login-btn" :disabled="loading">
          {{ loading ? '登录中...' : '登 录' }}
        </button>
      </form>

      <div class="login-hint">
        <p>演示账号</p>
        <p>管理员: dai / 123456</p>
        <p>店长: manager1 / 123456</p>
      </div>
    </div>
  </div>
</template>

<style scoped>
.login-page {
  width: 100vw;
  height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background: radial-gradient(ellipse at center, var(--bg-secondary) 0%, var(--bg-deepest) 70%);
}

.login-card {
  width: 400px;
  background: var(--bg-primary);
  border: 1px solid var(--border-card);
  border-radius: var(--radius-xl);
  padding: 40px;
  box-shadow: var(--shadow-lg);
}

.login-header { text-align: center; margin-bottom: 32px; }
.login-logo { font-size: 48px; margin-bottom: 12px; }
.login-title { font-size: 24px; font-weight: 700; color: var(--gold); }
.login-sub { font-size: 12px; color: var(--text-muted); margin-top: 4px; }

.login-form .form-group { margin-bottom: 16px; }
.login-form label { margin-bottom: 6px; }
.login-form input { padding: 10px 14px; font-size: 14px; }

.login-error {
  color: var(--danger);
  font-size: 12px;
  margin-bottom: 8px;
}

.login-btn {
  width: 100%;
  padding: 12px;
  background: linear-gradient(135deg, var(--gold), var(--gold-light));
  border: none;
  border-radius: var(--radius);
  color: #1a1a1a;
  font-size: 15px;
  font-weight: 600;
  cursor: pointer;
  transition: all var(--tr);
  font-family: inherit;
  margin-top: 8px;
}
.login-btn:hover:not(:disabled) { opacity: 0.9; transform: translateY(-1px); }
.login-btn:disabled { opacity: 0.5; cursor: not-allowed; }

.login-hint {
  margin-top: 24px;
  padding-top: 16px;
  border-top: 1px solid var(--border-subtle);
  text-align: center;
  font-size: 11px;
  color: var(--text-muted);
  line-height: 1.8;
}
</style>
