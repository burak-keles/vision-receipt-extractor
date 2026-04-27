<script setup lang="ts">
useSeoMeta({
  title: 'Dashboard — Invoice AI Processor',
  description: 'View all processed invoices and receipts.'
})

const { invoices, isLoading, error, fetchInvoices, removeInvoice } = useInvoiceList()

onMounted(fetchInvoices)
</script>

<template>
  <UContainer class="py-10">
    <div class="space-y-8">
      <div class="flex items-center justify-between">
        <div>
          <h1 class="text-3xl font-bold text-highlighted">
            Dashboard
          </h1>
          <p class="mt-2 text-muted">
            All processed invoices and receipts.
          </p>
        </div>
        <UButton label="Upload New" icon="i-lucide-upload" to="/" />
      </div>

      <template v-if="isLoading">
        <div class="grid grid-cols-1 sm:grid-cols-3 gap-4">
          <USkeleton v-for="i in 3" :key="i" class="h-24 rounded-xl" />
        </div>
        <USkeleton class="h-64 rounded-xl" />
      </template>

      <template v-else-if="error">
        <UAlert
          color="error"
          icon="i-lucide-alert-circle"
          title="Failed to load invoices"
          :description="error"
          :actions="[{ label: 'Retry', onClick: fetchInvoices }]"
        />
      </template>

      <template v-else-if="invoices.length === 0">
        <AppEmptyState
          icon="i-lucide-inbox"
          title="No invoices yet"
          description="Upload your first invoice to get started."
          button-label="Upload Invoice"
          button-to="/"
          button-icon="i-lucide-upload"
        />
      </template>

      <template v-else>
        <DashboardStatsBar :invoices="invoices" />
        <DashboardInvoiceTable :invoices="invoices" />
      </template>
    </div>
  </UContainer>
</template>
