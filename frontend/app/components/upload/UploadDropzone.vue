<script setup lang="ts">
const emit = defineEmits<{
  fileSelected: [file: File]
}>()

const isDragging = ref(false)
const pendingFile = ref<File | null>(null)
const showConfirmModal = ref(false)

const ACCEPTED_TYPES = ['image/jpeg', 'image/png', 'image/webp', 'application/pdf']

function handleFiles(files: FileList | File[] | null) {
  if (!files || files.length === 0) return
  const file = files instanceof FileList ? files[0] : files[0]
  if (!file) return

  if (!ACCEPTED_TYPES.includes(file.type)) {
    useToast().add({
      title: 'Invalid file type',
      description: 'Please upload a JPG, PNG, WEBP, or PDF file.',
      color: 'error',
      icon: 'i-lucide-alert-circle'
    })
    return
  }

  pendingFile.value = file
  showConfirmModal.value = true
}

function confirmUpload() {
  if (pendingFile.value) {
    emit('fileSelected', pendingFile.value)
  }
  showConfirmModal.value = false
  pendingFile.value = null
}

function cancelUpload() {
  showConfirmModal.value = false
  pendingFile.value = null
}

function onDrop(event: DragEvent) {
  isDragging.value = false
  handleFiles(event.dataTransfer?.files ?? null)
}

function onFileChange(event: Event) {
  const input = event.target as HTMLInputElement
  handleFiles(input.files)
  // Reset input so same file can be re-selected
  input.value = ''
}

function formatFileSize(bytes: number): string {
  if (bytes < 1024) return `${bytes} B`
  if (bytes < 1024 * 1024) return `${(bytes / 1024).toFixed(1)} KB`
  return `${(bytes / (1024 * 1024)).toFixed(1)} MB`
}
</script>

<template>
  <div>
    <div
      class="relative flex flex-col items-center justify-center w-full min-h-64 rounded-xl border-2 border-dashed transition-colors cursor-pointer"
      :class="isDragging ? 'border-primary bg-primary/5' : 'border-default hover:border-primary/60 hover:bg-elevated/50'"
      @dragover.prevent="isDragging = true"
      @dragleave.prevent="isDragging = false"
      @drop.prevent="onDrop"
      @click="($refs.fileInput as HTMLInputElement).click()"
    >
      <input
        ref="fileInput"
        type="file"
        accept="image/jpeg,image/png,image/webp,application/pdf"
        class="hidden"
        @change="onFileChange"
      >

      <div class="flex flex-col items-center gap-4 p-8 text-center pointer-events-none">
        <div class="flex items-center justify-center size-16 rounded-full bg-primary/10">
          <UIcon
            name="i-lucide-cloud-upload"
            class="size-8 text-primary"
          />
        </div>

        <div>
          <p class="text-base font-semibold text-highlighted">
            Drop your invoice here
          </p>
          <p class="mt-1 text-sm text-muted">
            or click to browse &mdash; JPG, PNG, WEBP, PDF up to 20 MB
          </p>
        </div>

        <UBadge
          color="neutral"
          variant="subtle"
          label="AI-powered extraction"
          icon="i-lucide-sparkles"
        />
      </div>
    </div>

    <!-- Confirmation Modal -->
    <UModal v-model:open="showConfirmModal">
      <template #content>
        <div class="p-6 space-y-4">
          <div class="flex items-center gap-3">
            <div class="flex items-center justify-center size-10 rounded-full bg-primary/10">
              <UIcon name="i-lucide-upload" class="size-5 text-primary" />
            </div>
            <div>
              <h3 class="text-base font-semibold text-highlighted">
                Process this file?
              </h3>
              <p class="text-sm text-muted">
                The file will be sent to Gemini AI for data extraction.
              </p>
            </div>
          </div>

          <div
            v-if="pendingFile"
            class="rounded-lg border border-default bg-elevated/50 p-3 space-y-1"
          >
            <div class="flex items-center gap-2">
              <UIcon name="i-lucide-file" class="size-4 text-muted shrink-0" />
              <span class="text-sm font-medium text-highlighted truncate">{{ pendingFile.name }}</span>
            </div>
            <p class="text-xs text-muted pl-6">
              {{ formatFileSize(pendingFile.size) }} &bull; {{ pendingFile.type }}
            </p>
          </div>

          <div class="flex gap-3 justify-end">
            <UButton
              label="Cancel"
              color="neutral"
              variant="outline"
              @click="cancelUpload"
            />
            <UButton
              label="Yes, process it"
              icon="i-lucide-sparkles"
              @click="confirmUpload"
            />
          </div>
        </div>
      </template>
    </UModal>
  </div>
</template>
