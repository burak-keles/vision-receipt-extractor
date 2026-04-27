import type { Invoice } from '~/types/invoice'

export function useInvoiceUpload() {
  const { processInvoice } = useInvoiceApi()

  const isLoading = ref(false)
  const result = ref<Invoice | null>(null)
  const error = ref<string | null>(null)
  const uploadedFile = ref<File | null>(null)

  async function upload(file: File, model?: string) {
    isLoading.value = true
    result.value = null
    error.value = null
    uploadedFile.value = file

    try {
      result.value = await processInvoice(file, model)
    }
    catch (err: unknown) {
      const fetchError = err as { data?: { detail?: string }, message?: string }
      error.value = fetchError?.data?.detail ?? fetchError?.message ?? 'An unexpected error occurred.'
    }
    finally {
      isLoading.value = false
    }
  }

  function reset() {
    isLoading.value = false
    result.value = null
    error.value = null
    uploadedFile.value = null
  }

  return {
    isLoading,
    result,
    error,
    uploadedFile,
    upload,
    reset
  }
}
