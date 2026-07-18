<script setup lang="ts">
import { computed } from 'vue'
import { Radar } from 'vue-chartjs'
import {
  Chart as ChartJS, RadialLinearScale, PointElement, LineElement, Tooltip, Legend, Filler,
} from 'chart.js'

ChartJS.register(RadialLinearScale, PointElement, LineElement, Tooltip, Legend, Filler)

const props = defineProps<{
  labels: string[]
  datasets: Array<{ label?: string; data: number[]; borderColor: string; bg: string; borderWidth?: number; borderDash?: number[] }>
}>()

const chartData = computed(() => ({
  labels: props.labels,
  datasets: props.datasets.map(d => ({
    label: d.label || '',
    data: d.data,
    borderColor: d.borderColor,
    backgroundColor: d.bg,
    pointBackgroundColor: d.borderColor,
    borderWidth: d.borderWidth || 2,
    borderDash: d.borderDash || [],
    pointRadius: 3,
  })),
}))

const options = {
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: {
      position: 'bottom' as const,
      labels: { color: '#9ca3af', usePointStyle: true, padding: 20, font: { size: 11 } },
    },
  },
  scales: {
    r: {
      grid: { color: 'rgba(255,255,255,0.08)' },
      ticks: { display: false, stepSize: 20 },
      pointLabels: { color: '#9ca3af', font: { size: 10 } },
    },
  },
}
</script>

<template>
  <Radar :data="chartData" :options="options" />
</template>
