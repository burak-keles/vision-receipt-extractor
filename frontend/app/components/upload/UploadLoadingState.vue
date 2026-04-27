<script setup lang="ts">
defineProps<{
  filename?: string
}>()
</script>

<template>
  <div class="flex flex-col items-center justify-center gap-6 py-16">
    <div class="relative flex items-center justify-center size-20">
      <div class="absolute inset-0 rounded-full border-4 border-primary/20" />
      <div class="absolute inset-0 rounded-full border-4 border-t-primary animate-spin" />
      <UIcon name="i-lucide-sparkles" class="size-8 text-primary" />
    </div>

    <div class="text-center">
      <p class="text-lg font-semibold text-highlighted">
        Analyzing your invoice...
      </p>
      <p class="mt-1 text-sm text-muted">
        Gemini Vision is extracting structured data
        <span v-if="filename"> from <span class="font-medium">{{ filename }}</span></span>
      </p>
    </div>

    <div class="w-full max-w-sm space-y-3">
      <USkeleton class="h-4 w-full rounded" />
      <USkeleton class="h-4 w-4/5 rounded" />
      <USkeleton class="h-4 w-3/5 rounded" />
    </div>
  </div>
</template>
