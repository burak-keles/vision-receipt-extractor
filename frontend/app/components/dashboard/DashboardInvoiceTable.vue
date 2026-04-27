<script setup lang="ts">
import type { InvoiceListItem } from '~/types/invoice'

defineProps<{
  invoices: InvoiceListItem[]
}>()

const router = useRouter()
const { formatDate, formatCurrency, formatDateTime } = useFormatters()

function onRowClick(invoice: InvoiceListItem) {
  router.push(`/invoice/${invoice.id}`)
}
</script>

<template>
  <div class="rounded-xl border border-default overflow-hidden">
    <table class="w-full text-sm">
      <thead class="bg-elevated/50 border-b border-default">
        <tr>
          <th class="text-left px-4 py-3 font-medium text-muted">
            Vendor
          </th>
          <th class="text-left px-4 py-3 font-medium text-muted">
            Date
          </th>
          <th class="text-right px-4 py-3 font-medium text-muted">
            Total
          </th>
          <th class="text-center px-4 py-3 font-medium text-muted">
            Currency
          </th>
          <th class="text-center px-4 py-3 font-medium text-muted">
            Items
          </th>
          <th class="text-left px-4 py-3 font-medium text-muted">
            Scanned At
          </th>
        </tr>
      </thead>
      <tbody>
        <tr
          v-for="invoice in invoices"
          :key="invoice.id"
          class="border-t border-default hover:bg-elevated/30 cursor-pointer transition-colors"
          @click="onRowClick(invoice)"
        >
          <td class="px-4 py-3">
            <div class="flex items-center gap-2">
              <UIcon name="i-lucide-store" class="size-4 text-muted shrink-0" />
              <span class="font-medium text-highlighted truncate max-w-40">{{ invoice.vendor_name }}</span>
            </div>
          </td>
          <td class="px-4 py-3 text-default">
            {{ formatDate(invoice.date) }}
          </td>
          <td class="px-4 py-3 text-right font-mono font-semibold text-highlighted">
            {{ formatCurrency(invoice.total_amount, invoice.currency) }}
          </td>
          <td class="px-4 py-3 text-center">
            <InvoiceStatusBadge :currency="invoice.currency" />
          </td>
          <td class="px-4 py-3 text-center">
            <UBadge
              :label="String(invoice.item_count)"
              color="neutral"
              variant="subtle"
            />
          </td>
          <td class="px-4 py-3 text-muted text-xs">
            {{ formatDateTime(invoice.created_at) }}
          </td>
        </tr>
      </tbody>
    </table>
  </div>
</template>
