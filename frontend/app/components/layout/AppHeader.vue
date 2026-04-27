<script setup lang="ts">
const showHelp = ref(false)
const route = useRoute()

const navItems = [
  { label: 'Upload', to: '/', icon: 'i-lucide-upload' },
  { label: 'Dashboard', to: '/dashboard', icon: 'i-lucide-layout-dashboard' },
  { label: 'Uploads', to: '/uploads', icon: 'i-lucide-folder-open' }
]
</script>

<template>
  <header class="sticky top-0 z-50 border-b border-default bg-background/80 backdrop-blur-sm">
    <div class="flex items-center justify-between h-14 px-4 max-w-7xl mx-auto gap-4">
      <!-- Logo -->
      <NuxtLink to="/" class="flex items-center gap-2 font-semibold text-highlighted shrink-0">
        <UIcon name="i-lucide-scan-text" class="size-6 text-primary" />
        <span class="hidden sm:block">Invoice AI Processor</span>
      </NuxtLink>

      <!-- Navigation -->
      <nav class="flex items-center gap-1">
        <NuxtLink
          v-for="item in navItems"
          :key="item.to"
          :to="item.to"
          class="flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-sm font-medium transition-colors whitespace-nowrap"
          :class="route.path === item.to
            ? 'bg-primary/10 text-primary'
            : 'text-muted hover:text-highlighted hover:bg-elevated'"
        >
          <UIcon :name="item.icon" class="size-4" />
          <span class="hidden sm:inline">{{ item.label }}</span>
        </NuxtLink>
      </nav>

      <!-- Right actions -->
      <div class="flex items-center gap-1 shrink-0">
        <UColorModeButton />
        <UButton
          icon="i-lucide-circle-help"
          color="neutral"
          variant="ghost"
          aria-label="Help"
          @click="showHelp = true"
        />
      </div>
    </div>
  </header>

  <LayoutAppHelpModal v-model:open="showHelp" />
</template>
