<script setup lang="ts">
defineProps<{
  open: boolean
  title: string
  description?: string
  confirmLabel?: string
  confirmColor?: 'error' | 'primary' | 'neutral'
  confirmIcon?: string
  isLoading?: boolean
}>()

const emit = defineEmits<{
  'update:open': [value: boolean]
  confirm: []
  cancel: []
}>()
</script>

<template>
  <UModal :open="open" @update:open="emit('update:open', $event)">
    <template #content>
      <div class="p-6 space-y-4">
        <div class="flex items-center gap-3">
          <div
            class="flex items-center justify-center size-10 rounded-full shrink-0"
            :class="confirmColor === 'error' ? 'bg-error/10' : 'bg-primary/10'"
          >
            <UIcon
              :name="confirmIcon ?? 'i-lucide-alert-circle'"
              class="size-5"
              :class="confirmColor === 'error' ? 'text-error' : 'text-primary'"
            />
          </div>
          <div>
            <h3 class="text-base font-semibold text-highlighted">
              {{ title }}
            </h3>
            <p v-if="description" class="text-sm text-muted">
              {{ description }}
            </p>
          </div>
        </div>

        <slot />

        <div class="flex gap-3 justify-end">
          <UButton
            label="Cancel"
            color="neutral"
            variant="outline"
            @click="emit('cancel')"
          />
          <UButton
            :label="confirmLabel ?? 'Confirm'"
            :color="confirmColor ?? 'primary'"
            :icon="confirmIcon"
            :loading="isLoading"
            @click="emit('confirm')"
          />
        </div>
      </div>
    </template>
  </UModal>
</template>
