<script setup lang="ts">
import { useRouter, useRoute } from 'vue-router'
import { useAuthStore } from '../../stores/auth'

const router = useRouter()
const route = useRoute()
const auth = useAuthStore()

const navItems = [
  { tab: 'dashboard', label: '首页概览', icon: '📊', path: '/dashboard' },
  { tab: 'tasks', label: '主动任务中心', icon: '📋', path: '/tasks' },
  { tab: 'people', label: '人效管理', icon: '👥', path: '/people' },
  { tab: 'goods', label: '货品管理', icon: '💎', path: '/goods' },
  { tab: 'scene', label: '场景运营', icon: '🏪', path: '/scene' },
  { tab: 'ai', label: 'AI智能辅助', icon: '🤖', path: '/ai' },
  { tab: 'review', label: '数据复盘考核', icon: '📈', path: '/review' },
]

function isActive(tab: string) {
  return route.path.includes(tab)
}

function navigate(tab: string) {
  router.push(`/${tab}`)
}

function handleLogout() {
  auth.logout()
  router.push('/login')
}
</script>

<template>
  <aside class="sidebar">
    <div class="sidebar-logo">
      <div class="logo-icon">💎</div>
      <div>
        <div class="logo-title">珠宝通</div>
        <div class="logo-sub">中国黄金 · 周六福 · 老庙 · 张万福 · 金六福</div>
      </div>
    </div>

    <nav class="sidebar-nav">
      <div
        v-for="item in navItems"
        :key="item.tab"
        :class="['nav-item', { active: isActive(item.tab) }]"
        @click="navigate(item.tab)"
      >
        <span class="nav-icon">{{ item.icon }}</span>
        <span>{{ item.label }}</span>
        <span v-if="isActive(item.tab)" class="nav-indicator"></span>
      </div>
    </nav>

    <div class="sidebar-footer">
      <div class="store-badge">{{ auth.storeName }}</div>
      <button class="logout-btn" @click="handleLogout">退出登录</button>
    </div>
  </aside>
</template>

<style scoped>
.sidebar {
  width: 240px;
  min-width: 240px;
  height: 100vh;
  background: var(--bg-deepest);
  border-right: 1px solid var(--border-subtle);
  display: flex;
  flex-direction: column;
  z-index: 10;
  user-select: none;
}

.sidebar-logo {
  padding: 20px;
  display: flex;
  align-items: center;
  gap: 12px;
  border-bottom: 1px solid var(--border-subtle);
}
.logo-icon { font-size: 28px; }
.logo-title { font-size: 18px; font-weight: 700; color: var(--gold); }
.logo-sub {
  font-size: 9px;
  color: var(--text-muted);
  margin-top: 2px;
  line-height: 1.3;
}

.sidebar-nav {
  flex: 1;
  padding: 12px 10px;
  display: flex;
  flex-direction: column;
  gap: 2px;
  overflow-y: auto;
}
.nav-item {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 11px 14px;
  border-radius: var(--radius);
  color: var(--text-secondary);
  cursor: pointer;
  transition: all var(--tr);
  position: relative;
  font-size: 13px;
}
.nav-item:hover {
  background: var(--bg-elevated);
  color: var(--text-primary);
}
.nav-item.active {
  background: var(--gold-bg);
  color: var(--gold);
  font-weight: 600;
}
.nav-icon { font-size: 16px; }
.nav-indicator {
  position: absolute;
  right: 12px;
  width: 4px;
  height: 4px;
  background: var(--gold);
  border-radius: 50%;
}

.sidebar-footer {
  padding: 14px 20px;
  border-top: 1px solid var(--border-subtle);
  display: flex;
  flex-direction: column;
  gap: 8px;
}
.store-badge {
  font-size: 11px;
  color: var(--gold);
  font-weight: 500;
  padding: 4px 10px;
  background: var(--gold-bg);
  border-radius: var(--radius-sm);
  text-align: center;
}
.logout-btn {
  padding: 6px;
  background: transparent;
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius);
  color: var(--text-muted);
  font-size: 11px;
  cursor: pointer;
  transition: all var(--tr);
  font-family: inherit;
}
.logout-btn:hover {
  border-color: var(--danger);
  color: var(--danger);
}
</style>
