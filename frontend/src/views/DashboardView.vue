<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { getDashboardOverview, getDashboardCharts, type DashboardOverview, type DashboardCharts } from '../api/dashboard'
import { getTasks, type TaskItem } from '../api/tasks'
import { useAppStore } from '../stores/app'
import KpiCard from '../components/common/KpiCard.vue'
import LineChart from '../components/charts/LineChart.vue'
import BarChart from '../components/charts/BarChart.vue'

const app = useAppStore()
const overview = ref<DashboardOverview | null>(null)
const charts = ref<DashboardCharts | null>(null)
const pendingTasks = ref<TaskItem[]>([])

onMounted(async () => {
  try {
    const [ov, ch, tk] = await Promise.all([
      getDashboardOverview(),
      getDashboardCharts(),
      getTasks(),
    ])
    overview.value = ov
    charts.value = ch
    pendingTasks.value = tk.tasks.filter(t => t.status === 'pending' || t.status === 'in_progress').slice(0, 5)
  } catch (e) {
    console.error('Dashboard load error:', e)
  }
})
</script>

<template>
  <div class="dashboard" v-if="overview">
    <!-- KPI Row -->
    <div class="kpi-row">
      <KpiCard label="今日任务完成率" :value="overview.task_completion_rate" unit="%" color="gold" />
      <KpiCard label="本月门店评分" :value="overview.store_score" unit="分" color="success" />
      <KpiCard label="今日销售额" :value="overview.today_sales / 10000" unit="万元" color="info" :isCurrency="true" />
      <KpiCard label="待处理预警" :value="overview.pending_alerts" unit="项" color="danger" />
    </div>

    <!-- Charts Row -->
    <div class="charts-row">
      <div class="card chart-card">
        <div class="section-title">7天任务完成趋势</div>
        <div style="height:200px;position:relative;overflow:hidden;">
          <LineChart
            v-if="charts"
            :labels="charts.trend_labels"
            :datasets="[
              { label: '人效', data: charts.trend_people, borderColor: '#3b82f6', bg: 'rgba(59,130,246,0.08)' },
              { label: '货品', data: charts.trend_goods, borderColor: '#8b5cf6', bg: 'rgba(139,92,246,0.08)' },
              { label: '场景', data: charts.trend_scene, borderColor: '#14b8a6', bg: 'rgba(20,184,166,0.08)' },
            ]"
            yMin="70" yMax="100" ySuffix="%"
          />
        </div>
      </div>
      <div class="card chart-card">
        <div class="section-title">Top5 员工本月销售</div>
        <div style="height:200px;position:relative;overflow:hidden;">
          <BarChart
            v-if="charts"
            :labels="charts.staff_labels"
            :values="charts.staff_sales"
            :colors="['#c9a96e','#c9a96ecc','#8b5cf6','#14b8a6','#f59e0b']"
            horizontal
          />
        </div>
      </div>
    </div>

    <!-- Bottom Row -->
    <div class="charts-row">
      <div class="card" style="flex:1;">
        <div class="section-title">最新任务提醒</div>
        <div v-if="pendingTasks.length">
          <div
            v-for="t in pendingTasks"
            :key="t.id"
            class="task-line"
          >
            <div>
              <span :class="['badge', `badge-${t.category === '人' ? 'people' : t.category === '货' ? 'goods' : 'place'}`]">{{ t.category }}</span>
              {{ t.title }}
            </div>
            <span class="countdown orange">⏰ {{ t.deadline }}</span>
          </div>
        </div>
        <p v-else style="color:var(--success);font-size:13px;">🎉 所有任务已完成，继续保持！</p>
      </div>
      <div class="card" style="flex:1;">
        <div class="section-title">连锁排名</div>
        <div class="rank-display">
          <div class="rank-number">#{{ overview.store_rank }}</div>
          <div class="rank-total">/ {{ overview.total_stores }} 家门店</div>
        </div>
        <div class="rank-label">当前排名</div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.kpi-row {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 14px;
  margin-bottom: 14px;
}

.charts-row {
  display: flex;
  gap: 14px;
  margin-bottom: 14px;
}
.chart-card { flex: 1; }

.task-line {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 8px 0;
  border-bottom: 1px solid var(--border-subtle);
  font-size: 12px;
}

.rank-display {
  display: flex;
  align-items: baseline;
  gap: 8px;
  padding: 20px 0 4px;
}
.rank-number {
  font-size: 42px;
  font-weight: 700;
  color: var(--gold);
}
.rank-total {
  font-size: 16px;
  color: var(--text-muted);
}
.rank-label {
  font-size: 13px;
  color: var(--text-secondary);
}
</style>
