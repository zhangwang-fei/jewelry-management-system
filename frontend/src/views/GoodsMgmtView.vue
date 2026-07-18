<script setup lang="ts">
import { ref, onMounted } from 'vue'
import client from '../api/client'
import { useAppStore } from '../stores/app'

const app = useAppStore()
const products = ref<any[]>([])
const stats = ref<any>(null)
const category = ref('all')

onMounted(async () => {
  const [prods, st] = await Promise.all([
    client.get('/products').then(r => r.data),
    client.get('/products/stats').then(r => r.data),
  ])
  products.value = prods
  stats.value = st
})

async function filterProducts(cat: string) {
  category.value = cat
  const params: any = {}
  if (cat !== 'all') params.category = cat
  const res = await client.get('/products', { params })
  products.value = res.data
}

const statusColor: Record<string, string> = { '爆款': 'success', '平销': 'info', '滞销': 'warning' }
const categories = ['all', '黄金', '钻石', 'K金', '古法金', '银饰']
</script>

<template>
  <div class="goods-mgmt">
    <!-- Stats Row -->
    <div class="stats-row" v-if="stats">
      <div class="stat-card"><div class="stat-num">{{ stats.total_sku }}</div><div class="stat-label">总SKU</div></div>
      <div class="stat-card"><div class="stat-num">{{ stats.hot_items }}</div><div class="stat-label">本月爆款</div></div>
      <div class="stat-card warn"><div class="stat-num">{{ stats.slow_moving }}</div><div class="stat-label">滞销预警</div></div>
      <div class="stat-card warn"><div class="stat-num">{{ stats.low_stock }}</div><div class="stat-label">低库存预警</div></div>
      <div class="stat-card"><div class="stat-num">{{ stats.new_this_month }}</div><div class="stat-label">高动销品</div></div>
    </div>

    <!-- Filters -->
    <div class="chip-group" style="margin-bottom:14px;">
      <div
        v-for="cat in categories" :key="cat"
        :class="['chip', { active: category === cat }]"
        @click="filterProducts(cat)"
      >{{ cat === 'all' ? '全部' : cat }}</div>
    </div>

    <!-- Table -->
    <div class="card">
      <table class="data-table">
        <thead>
          <tr>
            <th>SKU</th><th>品名</th><th>品类</th><th>品牌</th><th>售价</th><th>库存</th><th>月销量</th><th>状态</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="p in products" :key="p.id">
            <td style="color:var(--gold);">{{ p.sku }}</td>
            <td>{{ p.name }}</td>
            <td>{{ p.category }}</td>
            <td>{{ p.brand }}</td>
            <td>¥{{ p.price.toLocaleString() }}</td>
            <td>{{ p.stock }}</td>
            <td>{{ p.monthly_sales }}</td>
            <td><span :class="['badge', `badge-${statusColor[p.status] || 'info'}`]">{{ p.status }}</span></td>
          </tr>
        </tbody>
      </table>
    </div>

    <!-- Promotion Progress -->
    <div class="card" style="margin-top:14px;">
      <div class="section-title">7月新品推广计划</div>
      <div class="promo-steps">
        <div class="promo-step done"><div class="step-dot"></div>选品完成</div>
        <div class="promo-step done"><div class="step-dot"></div>培训进行中</div>
        <div class="promo-step"><div class="step-dot"></div>陈列待布置</div>
        <div class="promo-step"><div class="step-dot"></div>推广待启动</div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.stats-row { display: flex; gap: 12px; margin-bottom: 14px; }
.stat-card {
  flex: 1; background: var(--bg-secondary);
  border: 1px solid var(--border-card);
  border-radius: var(--radius-lg); padding: 14px;
  text-align: center;
}
.stat-card.warn { border-color: rgba(245,158,11,0.3); }
.stat-num { font-size: 24px; font-weight: 700; color: var(--text-primary); }
.stat-label { font-size: 11px; color: var(--text-muted); margin-top: 4px; }

.promo-steps {
  display: flex;
  justify-content: space-between;
  padding: 10px 0;
}
.promo-step {
  display: flex; align-items: center; gap: 8px;
  font-size: 12px; color: var(--text-muted);
}
.promo-step.done { color: var(--success); }
.step-dot {
  width: 10px; height: 10px; border-radius: 50%;
  background: var(--bg-input);
}
.promo-step.done .step-dot { background: var(--success); }
</style>
