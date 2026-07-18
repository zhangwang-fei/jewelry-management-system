<script setup lang="ts">
import { ref, onMounted } from 'vue'
import client from '../api/client'
import { useAppStore } from '../stores/app'

const app = useAppStore()
const inspections = ref<any[]>([])
const devices = ref<any[]>([])

onMounted(async () => {
  const [insp, dev] = await Promise.all([
    client.get('/inspections').then(r => r.data),
    client.get('/inspections/devices').then(r => r.data),
  ])
  inspections.value = insp
  devices.value = dev
})

async function runInspection() {
  app.showToast('巡检启动中...', 'info')
  try {
    const res = await client.post('/inspections', { type: '午' }, {
      headers: { 'Content-Type': 'multipart/form-data' },
    })
    app.showToast(`巡检完成 · AI评分${res.data.score}分`, 'success')
    const insp = await client.get('/inspections').then(r => r.data)
    inspections.value = insp
  } catch {
    app.showToast('巡检失败', 'error')
  }
}

const statusIcon: Record<string, string> = { normal: '✅', warning: '⚠️', fault: '❌' }

const areas = [
  { name: '黄金区', status: 'ok', color: 'var(--cat-people)' },
  { name: '钻石区', status: 'ok', color: 'var(--cat-goods)' },
  { name: 'K金区', status: 'issue', color: '#f59e0b' },
  { name: '古法金区', status: 'ok', color: 'var(--cat-place)' },
  { name: '银饰区', status: 'ok', color: '#14b8a6' },
]
</script>

<template>
  <div class="scene-ops">
    <!-- Inspection Status -->
    <div class="card">
      <div class="section-title">今日巡检状态</div>
      <div class="inspection-row">
        <div v-for="insp in inspections" :key="insp.id" class="inspection-item">
          <div class="insp-badge" :style="{ background: insp.score > 0 ? 'var(--success)' : 'var(--bg-input)' }">
            {{ insp.type }}
          </div>
          <div v-if="insp.score > 0" class="insp-score">{{ insp.score }}分</div>
          <div v-else class="insp-pending">待执行</div>
        </div>
      </div>
      <button class="btn btn-gold btn-sm" @click="runInspection" style="margin-top:12px;">🔍 发起巡检</button>
    </div>

    <!-- Store Area Map -->
    <div class="charts-row">
      <div class="card" style="flex:1;">
        <div class="section-title">门店区域状态</div>
        <div class="area-grid">
          <div
            v-for="area in areas" :key="area.name"
            :class="['area-box', { issue: area.status === 'issue' }]"
          >
            <div class="area-name">{{ area.name }}</div>
            <div class="area-status">{{ area.status === 'ok' ? '✅ 合规' : '⚠️ 有问题' }}</div>
          </div>
        </div>
      </div>
      <div class="card" style="flex:1;">
        <div class="section-title">设备状态</div>
        <div class="device-list">
          <div v-for="d in devices" :key="d.id" :class="['device-item', d.status]">
            <span>{{ d.icon }}</span>
            <span>{{ d.name }}</span>
            <span :class="['badge', `badge-${d.status === 'normal' ? 'success' : d.status === 'warning' ? 'warning' : 'danger'}`]" style="margin-left:auto;">{{ d.status_text }}</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.charts-row { display: flex; gap: 14px; margin-top: 14px; }

.inspection-row { display: flex; gap: 20px; }
.inspection-item { text-align: center; }
.insp-badge {
  width: 48px; height: 48px; border-radius: 50%;
  display: flex; align-items: center; justify-content: center;
  font-size: 14px; font-weight: 600; color: #fff; margin: 0 auto 6px;
  transition: all var(--tr);
}
.insp-score { color: var(--success); font-weight: 600; font-size: 13px; }
.insp-pending { color: var(--text-muted); font-size: 12px; }

.area-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 10px;
}
.area-box {
  padding: 16px;
  background: var(--bg-elevated);
  border-radius: var(--radius);
  border: 1px solid var(--border-subtle);
  text-align: center;
}
.area-box.issue { border-color: rgba(245,158,11,0.4); }
.area-name { font-weight: 600; color: var(--text-primary); margin-bottom: 4px; }
.area-status { font-size: 11px; }

.device-list { display: flex; flex-direction: column; gap: 4px; }
.device-item {
  display: flex; align-items: center; gap: 8px;
  padding: 8px 10px;
  background: var(--bg-elevated);
  border-radius: var(--radius-sm);
  font-size: 12px;
}
.device-item.fault { border-left: 3px solid var(--danger); }
.device-item.warning { border-left: 3px solid var(--warning); }
</style>
