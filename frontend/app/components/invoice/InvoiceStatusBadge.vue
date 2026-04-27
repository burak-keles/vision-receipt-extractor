<script setup lang="ts">
defineProps<{
  currency: string
}>()
</script>

<template>
  <UBadge
    color="primary"
    variant="subtle"
    :label="currency"
    icon="i-lucide-coins"
  />
</template>
