<script setup lang="ts">
import type { InvoiceListItem } from '~/types/invoice'

defineProps<{
  invoices: InvoiceListItem[]
  isLoading?: boolean
}>()

const emit = defineEmits<{
  deleted: [id: string]
}>()

const { formatCurrency, formatDateTime } = useFormatters()
const router = useRouter()
const toast = useToast()

const { itemToDelete, showConfirm, isDeleting, requestDelete, cancelDelete, confirmDelete } = useDeleteConfirm<InvoiceListItem>(
  async (invoice) => {
    emit('deleted', invoice.id)
    toast.add({
      title: 'Deleted',
      description: `"${invoice.vendor_name}" has been deleted.`,
      color: 'success',
      icon: 'i-lucide-trash-2'
    })
  }
)

function handleDeleteClick(invoice: InvoiceListItem, event: Event) {
  event.stopPropagation()
  requestDelete(invoice)
}
</script>

<template>
  <div class="space-y-3">
    <div class="flex items-center justify-between">
      <div class="flex items-center gap-2">
        <UIcon name="i-lucide-clock" class="size-4 text-muted" />
        <span class="text-sm font-medium text-muted">Recent Invoices</span>
      </div>
      <NuxtLink to="/dashboard" class="text-xs text-primary hover:underline">
        View all →
      </NuxtLink>
    </div>

    <template v-if="isLoading">
      <div class="space-y-2">
        <USkeleton v-for="i in 3" :key="i" class="h-12 rounded-lg" />
      </div>
    </template>

    <template v-else-if="invoices.length === 0">
      <p class="text-sm text-muted text-center py-4">
        No invoices yet. Upload your first one above!
      </p>
    </template>

    <template v-else>
      <div class="rounded-xl border border-default overflow-hidden">
        <div
          v-for="(invoice, index) in invoices"
          :key="invoice.id"
          class="flex items-center gap-3 px-4 py-3 hover:bg-elevated/50 cursor-pointer transition-colors"
          :class="index > 0 ? 'border-t border-default' : ''"
          @click="router.push(`/invoice/${invoice.id}`)"
        >
          <div class="flex items-center justify-center size-8 rounded-lg bg-primary/10 shrink-0">
            <UIcon name="i-lucide-file-text" class="size-4 text-primary" />
          </div>

          <div class="flex-1 min-w-0">
            <p class="text-sm font-medium text-highlighted truncate">
              {{ invoice.vendor_name }}
            </p>
            <p class="text-xs text-muted">
              {{ formatDateTime(invoice.created_at) }}
            </p>
          </div>

          <div class="flex items-center gap-3 shrink-0">
            <span class="text-sm font-mono font-semibold text-highlighted">
              {{ formatCurrency(invoice.total_amount, invoice.currency) }}
            </span>
            <UButton
              icon="i-lucide-trash-2"
              color="error"
              variant="ghost"
              size="xs"
              @click="handleDeleteClick(invoice, $event)"
            />
          </div>
        </div>
      </div>
    </template>

    <AppConfirmModal
      :open="showConfirm"
      title="Delete this invoice?"
      description="This action cannot be undone."
      confirm-label="Yes, delete it"
      confirm-color="error"
      confirm-icon="i-lucide-trash-2"
      :is-loading="isDeleting"
      @update:open="showConfirm = $event"
      @confirm="confirmDelete"
      @cancel="cancelDelete"
    >
      <div v-if="itemToDelete" class="rounded-lg border border-default bg-elevated/50 p-3">
        <p class="text-sm font-medium text-highlighted">
          {{ itemToDelete.vendor_name }}
        </p>
        <p class="text-xs text-muted mt-0.5">
          {{ formatDateTime(itemToDelete.created_at) }}
        </p>
      </div>
    </AppConfirmModal>
  </div>
</template>
