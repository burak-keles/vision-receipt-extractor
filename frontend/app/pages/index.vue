<script setup lang="ts">
import type { ModelsResponse } from '~/types/invoice'

useSeoMeta({
  title: 'Upload Invoice — Invoice AI Processor',
  description: 'Upload an invoice or receipt image and let AI extract structured data automatically.'
})

const { isLoading, result, error, uploadedFile, upload, reset } = useInvoiceUpload()
const { getImageUrl, listModels } = useInvoiceApi()
const { invoices: recentInvoices, isLoading: isLoadingRecent, fetchInvoices, removeInvoice } = useInvoiceList(5)

const toast = useToast()

// Model selection
const modelsData = ref<ModelsResponse | null>(null)
const selectedModel = ref<string>('')

onMounted(async () => {
  try {
    modelsData.value = await listModels()
    selectedModel.value = modelsData.value.default
  }
  catch {
    // Backend not available yet
  }
  await fetchInvoices()
})

const modelOptions = computed(() =>
  modelsData.value?.models.map(m => ({ label: m, value: m })) ?? []
)

async function handleFileSelected(file: File) {
  await upload(file, selectedModel.value || undefined)
  if (error.value) {
    toast.add({
      title: 'Extraction failed',
      description: error.value,
      color: 'error',
      icon: 'i-lucide-alert-circle'
    })
  }
  else {
    await fetchInvoices()
  }
}

const imageUrl = computed(() =>
  result.value ? getImageUrl(result.value.image_filename) : ''
)
</script>

<template>
  <UContainer class="py-10">
    <div class="max-w-4xl mx-auto space-y-8">
      <div>
        <h1 class="text-3xl font-bold text-highlighted">
          Invoice Processor
        </h1>
        <p class="mt-2 text-muted">
          Upload an invoice or receipt and Gemini Vision will extract structured data automatically.
        </p>
      </div>

      <Transition name="fade" mode="out-in">
        <UploadLoadingState
          v-if="isLoading"
          :filename="uploadedFile?.name"
        />

        <InvoiceDetailView
          v-else-if="result"
          :invoice="result"
          :image-url="imageUrl"
          :show-reset-button="true"
          @reset="reset"
        />

        <div v-else class="space-y-6">
          <!-- Model Selector -->
          <div v-if="modelOptions.length > 0" class="flex items-center gap-3">
            <UIcon name="i-lucide-cpu" class="size-4 text-muted shrink-0" />
            <span class="text-sm text-muted shrink-0">AI Model:</span>
            <USelectMenu
              v-model="selectedModel"
              :items="modelOptions"
              value-key="value"
              class="w-72"
            />
          </div>

          <UploadDropzone @file-selected="handleFileSelected" />

          <p v-if="error" class="text-sm text-error text-center">
            <UIcon name="i-lucide-alert-circle" class="inline size-4 mr-1" />
            {{ error }}
          </p>

          <USeparator />

          <DashboardRecentInvoicesList
            :invoices="recentInvoices"
            :is-loading="isLoadingRecent"
            @deleted="removeInvoice($event)"
          />
        </div>
      </Transition>
    </div>
  </UContainer>
</template>

<style scoped>
.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.2s ease;
}
.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}
</style>
