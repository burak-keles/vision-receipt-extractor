<script setup lang="ts">
import type { Invoice } from '~/types/invoice'

const route = useRoute()
const router = useRouter()
const { getInvoice, getImageUrl } = useInvoiceApi()

const invoice = ref<Invoice | null>(null)
const isLoading = ref(true)
const error = ref<string | null>(null)

useSeoMeta({
  title: 'Invoice Detail — Invoice AI Processor'
})

async function fetchInvoice() {
  isLoading.value = true
  error.value = null
  try {
    invoice.value = await getInvoice(route.params.id as string)
  }
  catch (err: unknown) {
    const fetchError = err as { data?: { detail?: string }, message?: string }
    error.value = fetchError?.data?.detail ?? fetchError?.message ?? 'Invoice not found.'
  }
  finally {
    isLoading.value = false
  }
}

onMounted(fetchInvoice)

const imageUrl = computed(() =>
  invoice.value ? getImageUrl(invoice.value.image_filename) : ''
)
</script>

<template>
  <UContainer class="py-10">
    <div class="space-y-6">
      <UButton
        icon="i-lucide-arrow-left"
        color="neutral"
        variant="ghost"
        to="/dashboard"
        label="Back to Dashboard"
      />

      <template v-if="isLoading">
        <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
          <USkeleton class="h-96 rounded-xl" />
          <USkeleton class="h-96 rounded-xl" />
        </div>
      </template>

      <template v-else-if="error">
        <UAlert
          color="error"
          icon="i-lucide-alert-circle"
          title="Invoice not found"
          :description="error"
        />
      </template>

      <InvoiceDetailView
        v-else-if="invoice"
        :invoice="invoice"
        :image-url="imageUrl"
        :show-delete-button="true"
        @deleted="router.push('/dashboard')"
        @saved="invoice = $event"
      />
    </div>
  </UContainer>
</template>
