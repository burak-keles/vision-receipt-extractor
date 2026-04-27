<script setup lang="ts">
useHead({
  meta: [
    { name: 'viewport', content: 'width=device-width, initial-scale=1' }
  ],
  link: [
    { rel: 'icon', href: '/favicon.ico' }
  ],
  htmlAttrs: {
    lang: 'en'
  }
})
</script>

<template>
  <UApp>
    <div class="min-h-screen flex flex-col">
      <LayoutAppHeader />
      <UMain class="flex-1">
        <NuxtPage />
      </UMain>
      <LayoutAppFooter />
    </div>
  </UApp>
</template>
