<script setup lang="ts">
import { useAuthStore } from '../../stores/auth'
import { useRoute } from 'vue-router'
import { computed } from 'vue'

const auth = useAuthStore()
const route = useRoute()

const breadcrumbMap: Record<string, string> = {
  dashboard: '首页概览',
  tasks: '主动任务中心',
  people: '人效管理',
  goods: '货品管理',
  scene: '场景运营',
  ai: 'AI智能辅助',
  review: '数据复盘考核',
}

const currentPage = computed(() => {
  const path = route.path.split('/')[1]
  return breadcrumbMap[path] || '首页概览'
})
</script>

<template>
  <header class="topbar">
    <div class="topbar-left">
      <span class="breadcrumb">🏠 首页</span>
      <span class="breadcrumb-sep">›</span>
      <span class="breadcrumb-current">{{ currentPage }}</span>
    </div>
    <div class="topbar-right">
      <div class="topbar-user">
        <div class="user-avatar">{{ auth.user?.avatar || '👤' }}</div>
        <div class="user-info">
          <div class="user-name">{{ auth.user?.name || '用户' }}</div>
          <div class="user-role">{{ auth.user?.role === 'admin' ? '管理员' : auth.user?.role === 'store_mgr' ? '店长' : '导购' }}</div>
        </div>
      </div>
    </div>
  </header>
</template>

<style scoped>
.topbar {
  height: 56px;
  min-height: 56px;
  background: var(--bg-primary);
  border-bottom: 1px solid var(--border-subtle);
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 24px;
  z-index: 5;
}

.topbar-left {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 12px;
}
.breadcrumb { color: var(--text-secondary); }
.breadcrumb-sep { color: var(--text-muted); margin: 0 4px; }
.breadcrumb-current { color: var(--gold); font-weight: 500; }

.topbar-right {
  display: flex;
  align-items: center;
  gap: 16px;
}
.topbar-user {
  display: flex;
  align-items: center;
  gap: 10px;
}
.user-avatar {
  width: 34px;
  height: 34px;
  border-radius: 50%;
  background: var(--gold-bg);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 16px;
  border: 1px solid var(--gold-border);
}
.user-name { font-size: 13px; color: var(--text-primary); font-weight: 500; }
.user-role { font-size: 10px; color: var(--text-muted); }
</style>
