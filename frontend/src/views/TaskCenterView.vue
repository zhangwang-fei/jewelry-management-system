<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { getTasks, completeTask, type TaskItem } from '../api/tasks'
import { useAppStore } from '../stores/app'

const app = useAppStore()
const tasks = ref<TaskItem[]>([])
const filter = ref('all')
const loading = ref(false)

const periodLabel: Record<string, string> = { daily: '每日', weekly: '每周', monthly: '每月', quarterly: '季度' }
const statusMap: Record<string, [string, string]> = {
  completed: ['已完成', 'success'],
  in_progress: ['执行中', 'info'],
  pending: ['待执行', 'warning'],
  overdue: ['已超时', 'danger'],
}

async function loadTasks() {
  loading.value = true
  try {
    const res = await getTasks(filter.value === 'all' ? undefined : filter.value)
    tasks.value = res.tasks
  } finally {
    loading.value = false
  }
}

async function handleComplete(taskId: number) {
  try {
    await completeTask(taskId)
    app.showToast('任务已完成', 'success')
    await loadTasks()
  } catch {
    app.showToast('操作失败', 'error')
  }
}

function setFilter(f: string) {
  filter.value = f
  loadTasks()
}

const summary = () => {
  const pending = tasks.value.filter(t => t.status === 'pending' || t.status === 'in_progress').length
  const overdue = tasks.value.filter(t => t.status === 'overdue').length
  return { pending, overdue }
}

onMounted(loadTasks)
</script>

<template>
  <div class="task-center">
    <div class="task-summary">
      <div class="summary-item">📋 今日待办 <strong>{{ summary().pending }}</strong></div>
      <div class="summary-item">⚠️ 超时未完成 <strong style="color:var(--danger)">{{ summary().overdue }}</strong></div>
      <div class="summary-item">📊 总任务 <strong>{{ tasks.length }}</strong></div>
    </div>

    <div class="chip-group task-filters">
      <div :class="['chip', { active: filter === 'all' }]" @click="setFilter('all')">全部 ({{ tasks.length }})</div>
      <div :class="['chip', { active: filter === 'daily' }]" @click="setFilter('daily')">每日</div>
      <div :class="['chip', { active: filter === 'weekly' }]" @click="setFilter('weekly')">每周</div>
      <div :class="['chip', { active: filter === 'monthly' }]" @click="setFilter('monthly')">每月</div>
      <div :class="['chip', { active: filter === 'quarterly' }]" @click="setFilter('quarterly')">季度</div>
    </div>

    <div class="task-grid">
      <div
        v-for="t in tasks"
        :key="t.id"
        :class="['task-card', t.status]"
      >
        <div class="task-card-header">
          <span :class="['badge', `badge-${t.category === '人' ? 'people' : t.category === '货' ? 'goods' : 'place'}`]">{{ t.category_icon }} {{ t.category }}</span>
          <span class="badge badge-count">{{ t.period }}</span>
          <span :class="['badge', `badge-${(statusMap[t.status] || ['', 'info'])[1]}`" style="margin-left:auto">{{ (statusMap[t.status] || ['', ''])[0] }}</span>
        </div>
        <div class="task-card-title">{{ t.title }}</div>
        <div class="task-card-meta">
          <span>⏰ {{ t.deadline }}</span>
          <span v-if="t.requires_photo">📸 需拍照</span>
        </div>
        <div class="task-card-actions">
          <button
            v-if="t.status === 'pending' || t.status === 'in_progress'"
            class="btn btn-gold btn-xs"
            @click="handleComplete(t.id)"
          >去执行</button>
          <button
            v-if="t.status === 'overdue'"
            class="btn btn-danger btn-xs"
            @click="handleComplete(t.id)"
          >立即处理</button>
          <span v-if="t.status === 'completed'" class="badge badge-success">✅ 已完成</span>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.task-summary {
  display: flex;
  gap: 24px;
  margin-bottom: 14px;
  padding: 10px 16px;
  background: var(--bg-secondary);
  border-radius: var(--radius);
  border: 1px solid var(--border-card);
}
.summary-item { font-size: 12px; color: var(--text-secondary); }
.summary-item strong { color: var(--text-primary); margin-left: 6px; }

.task-filters { margin-bottom: 14px; }

.task-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 12px;
}

.task-card {
  background: var(--bg-secondary);
  border: 1px solid var(--border-card);
  border-radius: var(--radius-lg);
  padding: 14px;
  transition: all var(--tr);
  cursor: pointer;
}
.task-card:hover { border-color: var(--gold-border); }
.task-card.overdue { border-left: 3px solid var(--danger); }
.task-card.completed { opacity: 0.6; }

.task-card-header { display: flex; align-items: center; gap: 6px; margin-bottom: 8px; }
.task-card-title { font-size: 13px; font-weight: 600; color: var(--text-primary); margin-bottom: 8px; }
.task-card-meta { display: flex; gap: 12px; font-size: 11px; color: var(--text-muted); margin-bottom: 10px; }
.task-card-actions { display: flex; gap: 6px; }
</style>
