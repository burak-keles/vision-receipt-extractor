<script setup lang="ts">
defineProps<{
  imageUrl: string
  filename: string
}>()

const showZoom = ref(false)
</script>

<template>
  <div class="flex flex-col gap-3 h-full">
    <div class="flex items-center justify-between">
      <div class="flex items-center gap-2">
        <UIcon name="i-lucide-image" class="size-4 text-muted" />
        <span class="text-sm font-medium text-muted">Original Document</span>
      </div>
      <UButton
        icon="i-lucide-zoom-in"
        color="neutral"
        variant="ghost"
        size="xs"
        label="Fullscreen"
        @click="showZoom = true"
      />
    </div>

    <div
      class="flex-1 rounded-xl overflow-hidden border border-default bg-elevated/30 cursor-zoom-in"
      @click="showZoom = true"
    >
      <img
        :src="imageUrl"
        :alt="filename"
        class="w-full h-full object-contain"
      >
    </div>

    <p class="text-xs text-muted truncate text-center">
      {{ filename }}
    </p>

    <!-- Fullscreen Zoom Modal -->
    <UModal
      v-model:open="showZoom"
      fullscreen
    >
      <template #content>
        <div class="relative flex flex-col h-full bg-black/95">
          <div class="flex items-center justify-between p-4">
            <p class="text-sm text-white/70 truncate">
              {{ filename }}
            </p>
            <UButton
              icon="i-lucide-x"
              color="neutral"
              variant="ghost"
              @click="showZoom = false"
            />
          </div>
          <div class="flex-1 flex items-center justify-center p-4 overflow-auto">
            <img
              :src="imageUrl"
              :alt="filename"
              class="max-w-full max-h-full object-contain rounded-lg"
            >
          </div>
        </div>
      </template>
    </UModal>
  </div>
</template>
