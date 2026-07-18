<script setup lang="ts">
import { computed } from 'vue'
import { Bar } from 'vue-chartjs'
import { Chart as ChartJS, BarElement, LinearScale, CategoryScale, Tooltip, Legend } from 'chart.js'

ChartJS.register(BarElement, LinearScale, CategoryScale, Tooltip, Legend)

const props = defineProps<{
  labels: string[]
  values: number[]
  colors: string[]
  horizontal?: boolean
}>()

const chartData = computed(() => ({
  labels: props.labels,
  datasets: [{
    data: props.values,
    backgroundColor: props.colors,
    borderRadius: 6,
  }],
}))

const options = computed(() => ({
  indexAxis: props.horizontal ? 'y' : 'x',
  responsive: true,
  maintainAspectRatio: false,
  plugins: { legend: { display: false } },
  scales: {
    x: {
      grid: { color: 'rgba(255,255,255,0.04)' },
      ticks: {
        color: '#6b7280',
        font: { size: 10 },
        callback: props.horizontal ? (v: any) => `¥${(v / 10000).toFixed(1)}w` : undefined,
      },
    },
    y: {
      grid: { color: 'rgba(255,255,255,0.04)' },
      ticks: {
        color: props.horizontal ? '#9ca3af' : '#6b7280',
        font: { size: props.horizontal ? 11 : 10 },
      },
    },
  },
}))
</script>

<template>
  <Bar :data="chartData" :options="options" />
</template>
