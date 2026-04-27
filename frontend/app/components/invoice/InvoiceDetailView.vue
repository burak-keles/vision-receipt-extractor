<script setup lang="ts">
import type { Invoice } from '~/types/invoice'

const props = defineProps<{
  invoice: Invoice
  imageUrl: string
  showResetButton?: boolean
  showDeleteButton?: boolean
}>()

const emit = defineEmits<{
  reset: []
  saved: [invoice: Invoice]
  deleted: []
}>()

const { deleteInvoice } = useInvoiceApi()
const toast = useToast()

const currentInvoice = ref<Invoice>({ ...props.invoice, items: [...props.invoice.items] })

watch(() => props.invoice, (val) => {
  currentInvoice.value = { ...val, items: [...val.items] }
}, { deep: true })

function onSaved(updated: Invoice) {
  currentInvoice.value = updated
  emit('saved', updated)
}

const { showConfirm, isDeleting, requestDelete, cancelDelete, confirmDelete } = useDeleteConfirm<Invoice>(
  async (inv) => {
    await deleteInvoice(inv.id)
    toast.add({
      title: 'Deleted',
      description: 'Invoice has been deleted.',
      color: 'success',
      icon: 'i-lucide-trash-2'
    })
    emit('deleted')
  }
)
</script>

<template>
  <div class="space-y-4">
    <!-- Header bar -->
    <div class="flex items-center justify-between">
      <div class="flex items-center gap-2">
        <UIcon name="i-lucide-check-circle" class="size-5 text-success" />
        <h2 class="text-lg font-semibold text-highlighted">
          {{ currentInvoice.vendor_name }}
        </h2>
        <InvoiceStatusBadge :currency="currentInvoice.currency" />
      </div>

      <div class="flex items-center gap-2">
        <UButton
          v-if="showDeleteButton"
          icon="i-lucide-trash-2"
          color="error"
          variant="outline"
          size="sm"
          label="Delete"
          @click="requestDelete(currentInvoice)"
        />
        <UButton
          v-if="showResetButton"
          label="Process another"
          icon="i-lucide-refresh-cw"
          color="neutral"
          variant="outline"
          size="sm"
          @click="emit('reset')"
        />
      </div>
    </div>

    <!-- Split-screen -->
    <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
      <UCard class="min-h-96">
        <InvoiceImagePreview
          :image-url="imageUrl"
          :filename="currentInvoice.original_filename"
        />
      </UCard>

      <UCard>
        <InvoiceDataForm
          :invoice="currentInvoice"
          :editable="true"
          @saved="onSaved"
        />
      </UCard>
    </div>

    <!-- Delete Confirmation -->
    <AppConfirmModal
      :open="showConfirm"
      title="Delete this invoice?"
      description="This action cannot be undone. The invoice and its image will be permanently deleted."
      confirm-label="Yes, delete it"
      confirm-color="error"
      confirm-icon="i-lucide-trash-2"
      :is-loading="isDeleting"
      @update:open="showConfirm = $event"
      @confirm="confirmDelete"
      @cancel="cancelDelete"
    />
  </div>
</template>
