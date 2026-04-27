<script setup lang="ts">
defineProps<{
  icon?: string
  title: string
  description?: string
  buttonLabel?: string
  buttonTo?: string
  buttonIcon?: string
}>()
</script>

<template>
  <div class="flex flex-col items-center justify-center py-20 gap-4 text-center">
    <div class="flex items-center justify-center size-16 rounded-full bg-elevated">
      <UIcon :name="icon ?? 'i-lucide-inbox'" class="size-8 text-muted" />
    </div>
    <div>
      <p class="text-base font-semibold text-highlighted">
        {{ title }}
      </p>
      <p v-if="description" class="mt-1 text-sm text-muted">
        {{ description }}
      </p>
    </div>
    <UButton
      v-if="buttonLabel && buttonTo"
      :label="buttonLabel"
      :icon="buttonIcon ?? 'i-lucide-arrow-right'"
      :to="buttonTo"
    />
  </div>
</template>
