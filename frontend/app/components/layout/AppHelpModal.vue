<script setup lang="ts">
const open = defineModel<boolean>('open', { default: false })
</script>

<template>
  <UModal v-model:open="open">
    <template #content>
      <div class="p-6 space-y-5 max-w-lg">
        <div class="flex items-center gap-3">
          <div class="flex items-center justify-center size-10 rounded-full bg-primary/10">
            <UIcon name="i-lucide-circle-help" class="size-5 text-primary" />
          </div>
          <h2 class="text-lg font-semibold text-highlighted">
            How to use Invoice AI Processor
          </h2>
        </div>

        <div class="space-y-4 text-sm text-default">
          <div class="flex gap-3">
            <div class="flex items-center justify-center size-7 rounded-full bg-primary/10 shrink-0 mt-0.5">
              <span class="text-xs font-bold text-primary">1</span>
            </div>
            <div>
              <p class="font-medium text-highlighted">
                Upload an invoice or receipt
              </p>
              <p class="text-muted mt-0.5">
                Drag & drop or click the upload zone on the home page. Supported formats: JPG, PNG, WEBP, and PDF.
              </p>
            </div>
          </div>

          <div class="flex gap-3">
            <div class="flex items-center justify-center size-7 rounded-full bg-primary/10 shrink-0 mt-0.5">
              <span class="text-xs font-bold text-primary">2</span>
            </div>
            <div>
              <p class="font-medium text-highlighted">
                Choose an AI model
              </p>
              <p class="text-muted mt-0.5">
                Select the Gemini model you want to use for extraction. Faster models are great for simple receipts; Pro models handle complex invoices better.
              </p>
            </div>
          </div>

          <div class="flex gap-3">
            <div class="flex items-center justify-center size-7 rounded-full bg-primary/10 shrink-0 mt-0.5">
              <span class="text-xs font-bold text-primary">3</span>
            </div>
            <div>
              <p class="font-medium text-highlighted">
                Review & edit extracted data
              </p>
              <p class="text-muted mt-0.5">
                After processing, you'll see the original document alongside the extracted data. You can edit any field and add or remove line items, then save your changes.
              </p>
            </div>
          </div>

          <div class="flex gap-3">
            <div class="flex items-center justify-center size-7 rounded-full bg-primary/10 shrink-0 mt-0.5">
              <span class="text-xs font-bold text-primary">4</span>
            </div>
            <div>
              <p class="font-medium text-highlighted">
                View your history
              </p>
              <p class="text-muted mt-0.5">
                The Dashboard shows all processed invoices. Click any row to view details. You can also delete invoices you no longer need.
              </p>
            </div>
          </div>
        </div>

        <USeparator />

        <div class="flex items-center gap-2 text-xs text-muted">
          <UIcon name="i-lucide-shield-check" class="size-4 text-success" />
          <span>Your API key is stored only in your local <code class="font-mono bg-elevated px-1 rounded">.env</code> file and never shared.</span>
        </div>

        <div class="flex justify-end">
          <UButton
            label="Got it"
            @click="open = false"
          />
        </div>
      </div>
    </template>
  </UModal>
</template>
