// https://nuxt.com/docs/api/configuration/nuxt-config
export default defineNuxtConfig({
  compatibilityDate: '2025-01-15',

  modules: [
    '@nuxt/eslint',
    '@nuxt/ui'
  ],

  devtools: {
    enabled: true
  },

  css: ['~/assets/css/main.css'],

  // runtimeConfig.public.apiBase is used by the browser (client-side)
  // runtimeConfig.apiBase (private) would be used server-side only
  // Since all API calls are client-side ($fetch in composables), we only need public
  runtimeConfig: {
    public: {
      // In Docker: overridden by NUXT_PUBLIC_API_BASE env var in docker-compose.yml
      // Locally: defaults to localhost:8000
      apiBase: 'http://localhost:8000'
    }
  },

  eslint: {
    config: {
      stylistic: {
        commaDangle: 'never',
        braceStyle: '1tbs'
      }
    }
  }
})
