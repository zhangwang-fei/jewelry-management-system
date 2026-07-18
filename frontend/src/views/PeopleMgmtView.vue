<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { getEmployees, getEmployee, getEmployeeSales, getEmployeeCoachings, getAICoaching, type EmployeeItem, type EmployeeDetail } from '../api/employees'
import { useAppStore } from '../stores/app'
import LineChart from '../components/charts/LineChart.vue'
import RadarChart from '../components/charts/RadarChart.vue'
import DoughnutChart from '../components/charts/DoughnutChart.vue'

const app = useAppStore()
const employees = ref<EmployeeItem[]>([])
const selected = ref<EmployeeDetail | null>(null)
const coachings = ref<any[]>([])
const salesData = ref<{ labels: string[]; values: number[] } | null>(null)
const aiSuggestion = ref('')
const aiLoading = ref(false)

const gradeColors: Record<string, string> = { '标杆': '#c9a96e', '达标': '#10b981', '待提升': '#f59e0b' }

onMounted(async () => {
  const emps = await getEmployees()
  employees.value = emps
  if (emps.length) await selectEmployee(emps[0].id)
})

async function selectEmployee(id: number) {
  const [emp, sales, coaching] = await Promise.all([
    getEmployee(id), getEmployeeSales(id), getEmployeeCoachings(id),
  ])
  selected.value = emp
  salesData.value = sales
  coachings.value = coaching
  aiSuggestion.value = ''
}

async function generateAI() {
  if (!selected.value) return
  aiLoading.value = true
  aiSuggestion.value = '🤖 AI思考中...'
  try {
    const res = await getAICoaching(selected.value.id)
    aiSuggestion.value = res.suggestion
    app.showToast('AI建议已生成', 'success')
  } catch {
    aiSuggestion.value = 'AI服务暂不可用，请稍后重试'
  } finally {
    aiLoading.value = false
  }
}
</script>

<template>
  <div class="people-mgmt" v-if="selected">
    <!-- Employee Row -->
    <div class="emp-row">
      <div
        v-for="e in employees"
        :key="e.id"
        :class="['emp-card', { active: selected.id === e.id }]"
        @click="selectEmployee(e.id)"
      >
        <div class="emp-header">
          <div class="emp-avatar" :style="{ background: e.color }">{{ e.avatar }}</div>
          <div>
            <div class="emp-name">{{ e.name }}</div>
            <div class="emp-pos">{{ e.position }}</div>
          </div>
          <span class="badge" :style="{ background: gradeColors[e.grade] + '20', color: gradeColors[e.grade] }">{{ e.grade }}</span>
        </div>
        <div class="emp-kpis">
          <div class="kv"><div class="v">¥{{ (e.monthly_sales / 10000).toFixed(1) }}w</div><div class="l">月销售</div></div>
          <div class="kv"><div class="v">{{ (e.conversion_rate * 100).toFixed(0) }}%</div><div class="l">转化率</div></div>
          <div class="kv"><div class="v">{{ e.attach_rate }}</div><div class="l">连带率</div></div>
        </div>
      </div>
    </div>

    <!-- Detail Panel -->
    <div class="detail-row">
      <div class="card detail-left">
        <div class="section-title">{{ selected.name }} · 30天销售趋势</div>
        <div style="height:160px;position:relative;overflow:hidden;">
          <LineChart
            v-if="salesData"
            :labels="salesData.labels"
            :datasets="[{ label: '', data: salesData.values, borderColor: '#c9a96e', bg: 'rgba(201,169,110,0.08)' }]"
          />
        </div>
        <div class="section-title" style="margin-top:14px;">辅导记录</div>
        <div class="coaching-list">
          <div v-for="c in coachings" :key="c.id" class="coaching-item">
            <div class="coaching-header">
              <strong>{{ c.topic }}</strong>
              <span class="coaching-date">{{ c.date }}</span>
            </div>
            <p class="coaching-notes">{{ c.notes }}</p>
          </div>
        </div>
        <button class="btn btn-gold btn-sm" style="width:100%;justify-content:center;margin-top:8px;" @click="generateAI" :disabled="aiLoading">
          🤖 生成AI辅导建议
        </button>
        <div v-if="aiSuggestion" class="ai-coach-box">{{ aiSuggestion }}</div>
      </div>

      <div class="card detail-mid">
        <div class="section-title">6维能力雷达图</div>
        <div style="height:220px;position:relative;overflow:hidden;">
          <RadarChart
            v-if="selected"
            :labels="['产品知识','销售话术','客户维护','连带销售','客单价','服务态度']"
            :datasets="[{ data: Object.values(selected.radar), borderColor: '#c9a96e', bg: 'rgba(201,169,110,0.1)' }]"
          />
        </div>
      </div>

      <div class="card detail-right">
        <div class="section-title">团队总览</div>
        <div style="height:160px;position:relative;overflow:hidden;">
          <DoughnutChart
            :labels="['标杆','达标','待提升']"
            :values="[
              employees.filter(e=>e.grade==='标杆').length,
              employees.filter(e=>e.grade==='达标').length,
              employees.filter(e=>e.grade==='待提升').length
            ]"
            :colors="['#c9a96e','#10b981','#f59e0b']"
          />
        </div>
        <table class="data-table" style="margin-top:14px;">
          <thead><tr><th>排名</th><th>姓名</th><th>月销售</th><th>转化率</th></tr></thead>
          <tbody>
            <tr v-for="(e, i) in [...employees].sort((a,b)=>b.monthly_sales-a.monthly_sales)" :key="e.id" :class="{ 'row-gold': i < 3 }">
              <td>#{{ i + 1 }}</td>
              <td>{{ e.name }} · {{ e.position }}</td>
              <td>¥{{ (e.monthly_sales / 10000).toFixed(1) }}w</td>
              <td>{{ (e.conversion_rate * 100).toFixed(0) }}%</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<style scoped>
.emp-row {
  display: flex;
  gap: 10px;
  margin-bottom: 14px;
  overflow-x: auto;
  padding-bottom: 4px;
}
.emp-card {
  min-width: 200px;
  background: var(--bg-secondary);
  border: 1px solid var(--border-card);
  border-radius: var(--radius-lg);
  padding: 12px;
  cursor: pointer;
  transition: all var(--tr);
}
.emp-card:hover, .emp-card.active { border-color: var(--gold); }

.emp-header { display: flex; align-items: center; gap: 10px; margin-bottom: 8px; }
.emp-avatar {
  width: 36px; height: 36px; border-radius: 50%;
  display: flex; align-items: center; justify-content: center;
  font-size: 16px; color: #fff;
}
.emp-name { font-weight: 600; color: var(--text-primary); font-size: 13px; }
.emp-pos { font-size: 10px; color: var(--text-muted); }

.emp-kpis { display: flex; gap: 14px; }
.kv .v { font-size: 15px; font-weight: 600; color: var(--text-primary); }
.kv .l { font-size: 10px; color: var(--text-muted); }

.detail-row { display: flex; gap: 14px; }
.detail-left { flex: 2; }
.detail-mid { flex: 1.5; }
.detail-right { flex: 1.5; }

.coaching-list { max-height: 200px; overflow-y: auto; }
.coaching-item {
  padding: 8px 0;
  border-bottom: 1px solid var(--border-subtle);
}
.coaching-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 4px; }
.coaching-header strong { color: var(--text-primary); font-size: 12px; }
.coaching-date { font-size: 10px; color: var(--text-muted); }
.coaching-notes { font-size: 11px; color: var(--text-secondary); line-height: 1.5; }

.ai-coach-box {
  margin-top: 8px;
  padding: 10px;
  background: var(--gold-bg);
  border: 1px solid var(--gold-border);
  border-radius: var(--radius);
  font-size: 12px;
  color: var(--text-secondary);
  line-height: 1.6;
  white-space: pre-wrap;
}
</style>
