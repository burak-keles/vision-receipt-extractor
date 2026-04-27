<script setup lang="ts">
import type { InvoiceListItem } from '~/types/invoice'

const props = defineProps<{
  invoices: InvoiceListItem[]
}>()

const { formatCurrency, formatDate } = useFormatters()

const totalInvoices = computed(() => props.invoices.length)

const totalAmount = computed(() => {
  if (props.invoices.length === 0) return '—'
  const sum = props.invoices.reduce((acc, inv) => acc + inv.total_amount, 0)
  return formatCurrency(sum, props.invoices[0]?.currency || 'EUR')
})

const latestScan = computed(() => {
  if (props.invoices.length === 0) return '—'
  return formatDate(props.invoices[0]!.created_at)
})

const stats = computed(() => [
  {
    label: 'Total Invoices',
    value: String(totalInvoices.value),
    icon: 'i-lucide-file-text',
    description: 'Processed documents'
  },
  {
    label: 'Total Amount',
    value: totalAmount.value,
    icon: 'i-lucide-trending-up',
    description: 'Across all invoices'
  },
  {
    label: 'Latest Scan',
    value: latestScan.value,
    icon: 'i-lucide-clock',
    description: 'Most recent upload'
  }
])
</script>

<template>
  <div class="grid grid-cols-1 sm:grid-cols-3 gap-4">
    <UCard
      v-for="stat in stats"
      :key="stat.label"
    >
      <div class="flex items-start gap-3">
        <div class="flex items-center justify-center size-10 rounded-lg bg-primary/10 shrink-0">
          <UIcon :name="stat.icon" class="size-5 text-primary" />
        </div>
        <div>
          <p class="text-2xl font-bold text-highlighted">
            {{ stat.value }}
          </p>
          <p class="text-sm font-medium text-default">
            {{ stat.label }}
          </p>
          <p class="text-xs text-muted">
            {{ stat.description }}
          </p>
        </div>
      </div>
    </UCard>
  </div>
</template>
