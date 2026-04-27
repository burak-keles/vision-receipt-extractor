<script setup lang="ts">
import type { Invoice, InvoiceUpdate } from '~/types/invoice'

const props = defineProps<{
  invoice: Invoice
  editable?: boolean
}>()

const emit = defineEmits<{
  saved: [invoice: Invoice]
}>()

const { updateInvoice } = useInvoiceApi()
const toast = useToast()

// Local editable copy
const form = ref<InvoiceUpdate>({
  vendor_name: props.invoice.vendor_name,
  date: props.invoice.date,
  total_amount: props.invoice.total_amount,
  tax_amount: props.invoice.tax_amount,
  currency: props.invoice.currency,
  items: props.invoice.items.map(item => ({
    id: item.id,
    description: item.description,
    price: item.price
  }))
})

const isSaving = ref(false)
const showSaveConfirm = ref(false)

function addItem() {
  form.value.items.push({ description: '', price: 0 })
}

function removeItem(index: number) {
  form.value.items.splice(index, 1)
}

async function doSave() {
  isSaving.value = true
  showSaveConfirm.value = false
  try {
    const updated = await updateInvoice(props.invoice.id, form.value)
    toast.add({
      title: 'Saved',
      description: 'Invoice updated successfully.',
      color: 'success',
      icon: 'i-lucide-check-circle'
    })
    emit('saved', updated)
  }
  catch (err: unknown) {
    const fetchError = err as { data?: { detail?: string }, message?: string }
    toast.add({
      title: 'Save failed',
      description: fetchError?.data?.detail ?? fetchError?.message ?? 'Could not save changes.',
      color: 'error',
      icon: 'i-lucide-alert-circle'
    })
  }
  finally {
    isSaving.value = false
  }
}

// Sync when invoice prop changes
watch(() => props.invoice, (newInvoice) => {
  form.value = {
    vendor_name: newInvoice.vendor_name,
    date: newInvoice.date,
    total_amount: newInvoice.total_amount,
    tax_amount: newInvoice.tax_amount,
    currency: newInvoice.currency,
    items: newInvoice.items.map(item => ({
      id: item.id,
      description: item.description,
      price: item.price
    }))
  }
}, { deep: true })
</script>

<template>
  <div class="flex flex-col gap-5 h-full">
    <div class="flex items-center justify-between">
      <div class="flex items-center gap-2">
        <UIcon name="i-lucide-file-text" class="size-4 text-muted" />
        <span class="text-sm font-medium text-muted">Extracted Data</span>
      </div>
      <div class="flex items-center gap-2">
        <InvoiceStatusBadge :currency="form.currency" />
        <UButton
          v-if="editable"
          label="Save"
          icon="i-lucide-save"
          size="xs"
          :loading="isSaving"
          @click="showSaveConfirm = true"
        />
      </div>
    </div>

    <div class="grid grid-cols-1 gap-4">
      <UFormField label="Vendor / Merchant">
        <UInput
          v-model="form.vendor_name"
          icon="i-lucide-store"
          :readonly="!editable"
          class="w-full"
        />
      </UFormField>

      <div class="grid grid-cols-2 gap-4">
        <UFormField label="Date">
          <UInput
            v-model="form.date"
            icon="i-lucide-calendar"
            :readonly="!editable"
            class="w-full"
          />
        </UFormField>

        <UFormField label="Currency">
          <UInput
            v-model="form.currency"
            icon="i-lucide-coins"
            :readonly="!editable"
            class="w-full"
          />
        </UFormField>
      </div>

      <div class="grid grid-cols-2 gap-4">
        <UFormField label="Total Amount">
          <UInput
            v-model.number="form.total_amount"
            icon="i-lucide-receipt"
            type="number"
            step="0.01"
            :readonly="!editable"
            class="w-full font-mono"
          />
        </UFormField>

        <UFormField label="Tax Amount">
          <UInput
            v-model.number="form.tax_amount"
            icon="i-lucide-percent"
            type="number"
            step="0.01"
            :readonly="!editable"
            class="w-full font-mono"
          />
        </UFormField>
      </div>
    </div>

    <USeparator />

    <!-- Line Items -->
    <div class="space-y-3">
      <div class="flex items-center justify-between">
        <div class="flex items-center gap-2">
          <UIcon name="i-lucide-list" class="size-4 text-muted" />
          <span class="text-sm font-medium text-muted">Line Items ({{ form.items.length }})</span>
        </div>
        <UButton
          v-if="editable"
          label="Add Item"
          icon="i-lucide-plus"
          size="xs"
          color="neutral"
          variant="outline"
          @click="addItem"
        />
      </div>

      <div v-if="form.items.length === 0" class="text-center py-4 text-muted text-sm">
        <UIcon name="i-lucide-package-open" class="size-5 mx-auto mb-1" />
        No line items
      </div>

      <div v-else class="space-y-2">
        <div
          v-for="(item, index) in form.items"
          :key="index"
          class="flex items-center gap-2"
        >
          <UInput
            v-model="item.description"
            placeholder="Description"
            :readonly="!editable"
            class="flex-1"
          />
          <UInput
            v-model.number="item.price"
            type="number"
            step="0.01"
            placeholder="Price"
            :readonly="!editable"
            class="w-28 font-mono"
          />
          <UButton
            v-if="editable"
            icon="i-lucide-trash-2"
            color="error"
            variant="ghost"
            size="xs"
            @click="removeItem(index)"
          />
        </div>
      </div>
    </div>

    <!-- Save Confirmation Modal -->
    <UModal v-model:open="showSaveConfirm">
      <template #content>
        <div class="p-6 space-y-4">
          <div class="flex items-center gap-3">
            <div class="flex items-center justify-center size-10 rounded-full bg-primary/10">
              <UIcon name="i-lucide-save" class="size-5 text-primary" />
            </div>
            <div>
              <h3 class="text-base font-semibold text-highlighted">
                Save changes?
              </h3>
              <p class="text-sm text-muted">
                Your edits will be saved to the database.
              </p>
            </div>
          </div>
          <div class="flex gap-3 justify-end">
            <UButton label="Cancel" color="neutral" variant="outline" @click="showSaveConfirm = false" />
            <UButton label="Yes, save" icon="i-lucide-save" :loading="isSaving" @click="doSave" />
          </div>
        </div>
      </template>
    </UModal>
  </div>
</template>
