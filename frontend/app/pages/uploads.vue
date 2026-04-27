<script setup lang="ts">
useSeoMeta({
  title: 'Uploads — Invoice AI Processor',
  description: 'Manage all uploaded invoice files.'
})

const { invoices, isLoading, error, fetchInvoices, removeInvoice } = useInvoiceList()
const { getImageUrl } = useInvoiceApi()
const { formatDateTime } = useFormatters()
const router = useRouter()
const toast = useToast()

onMounted(fetchInvoices)

const { itemToDelete, showConfirm, isDeleting, requestDelete, cancelDelete, confirmDelete } = useDeleteConfirm(
  async (invoice: typeof invoices.value[0]) => {
    const success = await removeInvoice(invoice.id)
    if (success) {
      toast.add({
        title: 'Deleted',
        description: `"${invoice.original_filename}" has been deleted.`,
        color: 'success',
        icon: 'i-lucide-trash-2'
      })
    }
  }
)
</script>

<template>
  <UContainer class="py-10">
    <div class="space-y-8">
      <div class="flex items-center justify-between">
        <div>
          <h1 class="text-3xl font-bold text-highlighted">
            Uploads
          </h1>
          <p class="mt-2 text-muted">
            All uploaded invoice files. Click to view details or delete.
          </p>
        </div>
        <UButton label="Upload New" icon="i-lucide-upload" to="/" />
      </div>

      <template v-if="isLoading">
        <div class="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 gap-4">
          <USkeleton v-for="i in 8" :key="i" class="h-48 rounded-xl" />
        </div>
      </template>

      <template v-else-if="error">
        <UAlert
          color="error"
          icon="i-lucide-alert-circle"
          title="Failed to load uploads"
          :description="error"
          :actions="[{ label: 'Retry', onClick: fetchInvoices }]"
        />
      </template>

      <template v-else-if="invoices.length === 0">
        <AppEmptyState
          icon="i-lucide-folder-open"
          title="No uploads yet"
          description="Upload your first invoice to get started."
          button-label="Upload Invoice"
          button-to="/"
          button-icon="i-lucide-upload"
        />
      </template>

      <template v-else>
        <div class="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 gap-4">
          <div
            v-for="invoice in invoices"
            :key="invoice.id"
            class="group relative rounded-xl border border-default overflow-hidden bg-elevated/30 hover:border-primary/50 transition-colors"
          >
            <div
              class="aspect-[3/4] overflow-hidden cursor-pointer bg-elevated"
              @click="router.push(`/invoice/${invoice.id}`)"
            >
              <img
                :src="getImageUrl(invoice.original_filename.endsWith('.pdf') ? invoice.original_filename.replace('.pdf', '.png') : invoice.original_filename)"
                :alt="invoice.original_filename"
                class="w-full h-full object-cover group-hover:scale-105 transition-transform duration-200"
                @error="($event.target as HTMLImageElement).style.display = 'none'"
              >
              <div class="absolute inset-0 flex items-center justify-center opacity-0 group-hover:opacity-100 transition-opacity bg-black/20">
                <UIcon name="i-lucide-eye" class="size-8 text-white" />
              </div>
            </div>

            <div class="p-3 space-y-1">
              <p class="text-xs font-medium text-highlighted truncate">
                {{ invoice.vendor_name }}
              </p>
              <p class="text-xs text-muted truncate">
                {{ invoice.original_filename }}
              </p>
              <p class="text-xs text-muted">
                {{ formatDateTime(invoice.created_at) }}
              </p>
            </div>

            <UButton
              icon="i-lucide-trash-2"
              color="error"
              variant="solid"
              size="xs"
              class="absolute top-2 right-2 opacity-0 group-hover:opacity-100 transition-opacity"
              @click.stop="requestDelete(invoice)"
            />
          </div>
        </div>
      </template>
    </div>

    <AppConfirmModal
      :open="showConfirm"
      title="Delete this file?"
      description="This will permanently delete the invoice and its image. This cannot be undone."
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
          {{ itemToDelete.original_filename }}
        </p>
      </div>
    </AppConfirmModal>
  </UContainer>
</template>
