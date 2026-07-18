<script setup lang="ts">
import { ref, onMounted } from 'vue'
import client from '../api/client'
import RadarChart from '../components/charts/RadarChart.vue'
import LineChart from '../components/charts/LineChart.vue'

const score = ref({ score: 0, rank: 0, total_stores: 0, store_name: '' })
const trend = ref<{ labels: string[]; values: number[] } | null>(null)
const chainRanking = ref<any[]>([])
const compareRadar = ref<any>(null)

onMounted(async () => {
  const [sc, tr, cr, radar] = await Promise.all([
    client.get('/review/store-score').then(r => r.data),
    client.get('/review/monthly-trend').then(r => r.data),
    client.get('/review/chain-ranking').then(r => r.data),
    client.get('/review/compare-radar').then(r => r.data),
  ])
  score.value = sc
  trend.value = tr
  chainRanking.value = cr
  compareRadar.value = radar
})
</script>

<template>
  <div class="data-review">
    <!-- Hero Score -->
    <div class="hero-card card">
      <div class="hero-score">{{ score.score }}</div>
      <div class="hero-label">
        本月综合评分 · {{ score.store_name }}
        <span class="hero-rank">连锁 #{{ score.rank }} / {{ score.total_stores }}</span>
      </div>
    </div>

    <div class="charts-row">
      <!-- Compare Radar -->
      <div class="card" style="flex:1;">
        <div class="section-title">8维度对比 · 本店 vs 连锁均值</div>
        <div style="height:280px;position:relative;overflow:hidden;">
          <RadarChart
            v-if="compareRadar"
            :labels="compareRadar.labels"
            :datasets="[
              { label: '本店', data: compareRadar.current, borderColor: '#c9a96e', bg: 'rgba(201,169,110,0.1)' },
              { label: '连锁均值', data: compareRadar.chain_avg, borderColor: '#6b7280', bg: 'rgba(107,114,128,0.05)', borderWidth: 1, borderDash: [4,4] },
            ]"
          />
        </div>
      </div>

      <!-- Monthly Trend -->
      <div class="card" style="flex:1;">
        <div class="section-title">月度评分趋势</div>
        <div style="height:280px;position:relative;overflow:hidden;">
          <LineChart
            v-if="trend"
            :labels="trend.labels"
            :datasets="[{ label: '', data: trend.values, borderColor: '#c9a96e', bg: 'rgba(201,169,110,0.1)' }]"
            yMin="80" yMax="96"
          />
        </div>
      </div>
    </div>

    <!-- Chain Ranking -->
    <div class="card" style="margin-top:14px;">
      <div class="section-title">连锁门店排名</div>
      <table class="data-table">
        <thead><tr><th>排名</th><th>门店</th><th>评分</th><th>变化</th></tr></thead>
        <tbody>
          <tr v-for="r in chainRanking" :key="r.rank" :class="{ 'row-gold': r.is_current }">
            <td>{{ r.rank === 1 ? '🥇' : r.rank === 2 ? '🥈' : r.rank === 3 ? '🥉' : '#' + r.rank }}</td>
            <td>{{ r.name }}</td>
            <td style="font-weight:600;">{{ r.score }}</td>
            <td :style="{ color: r.change.startsWith('+') ? 'var(--success)' : 'var(--danger)' }">{{ r.change }}</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<style scoped>
.hero-card {
  text-align: center;
  padding: 32px;
  margin-bottom: 14px;
}
.hero-score {
  font-size: 56px;
  font-weight: 700;
  color: var(--gold);
  line-height: 1;
}
.hero-label {
  font-size: 13px;
  color: var(--text-secondary);
  margin-top: 8px;
}
.hero-rank {
  display: inline-block;
  margin-left: 8px;
  padding: 2px 10px;
  background: var(--gold-bg);
  border-radius: var(--radius-sm);
  color: var(--gold);
  font-weight: 500;
}

.charts-row { display: flex; gap: 14px; }
</style>
