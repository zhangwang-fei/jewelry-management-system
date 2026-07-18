<script setup lang="ts">
import { computed } from 'vue'
import { Line } from 'vue-chartjs'
import {
  Chart as ChartJS, LineElement, PointElement, LinearScale, CategoryScale,
  Tooltip, Legend, Filler,
} from 'chart.js'

ChartJS.register(LineElement, PointElement, LinearScale, CategoryScale, Tooltip, Legend, Filler)

const props = defineProps<{
  labels: string[]
  datasets: Array<{ label: string; data: number[]; borderColor: string; bg: string }>
  yMin?: number
  yMax?: number
  ySuffix?: string
}>()

const chartData = computed(() => ({
  labels: props.labels,
  datasets: props.datasets.map(d => ({
    label: d.label,
    data: d.data,
    borderColor: d.borderColor,
    backgroundColor: d.bg,
    fill: true,
    tension: 0.4,
    pointBackgroundColor: d.borderColor,
    pointRadius: 3,
    pointHoverRadius: 5,
  })),
}))

const options = computed(() => ({
  responsive: true,
  maintainAspectRatio: false,
  plugins: {
    legend: {
      labels: { color: '#9ca3af', usePointStyle: true, padding: 20, font: { size: 11 } },
    },
  },
  scales: {
    x: {
      grid: { color: 'rgba(255,255,255,0.04)' },
      ticks: { color: '#6b7280', font: { size: 10 } },
    },
    y: {
      min: props.yMin,
      max: props.yMax,
      grid: { color: 'rgba(255,255,255,0.04)' },
      ticks: {
        color: '#6b7280',
        font: { size: 10 },
        callback: (v: any) => `${v}${props.ySuffix || ''}`,
      },
    },
  },
}))
</script>

<template>
  <Line :data="chartData" :options="options" />
</template>
