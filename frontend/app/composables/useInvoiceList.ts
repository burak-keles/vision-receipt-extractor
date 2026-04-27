import type { InvoiceListItem } from '~/types/invoice'

/**
 * Reusable composable for loading and managing a list of invoices.
 * Used by Dashboard, Uploads page, and Recent Invoices list.
 */
export function useInvoiceList(limit?: number) {
  const { listInvoices, deleteInvoice } = useInvoiceApi()
  const toast = useToast()

  const invoices = ref<InvoiceListItem[]>([])
  const isLoading = ref(false)
  const error = ref<string | null>(null)

  async function fetchInvoices() {
    isLoading.value = true
    error.value = null
    try {
      const response = await listInvoices()
      invoices.value = limit ? response.invoices.slice(0, limit) : response.invoices
    }
    catch (err: unknown) {
      const fetchError = err as { data?: { detail?: string }, message?: string }
      error.value = fetchError?.data?.detail ?? fetchError?.message ?? 'Failed to load invoices.'
    }
    finally {
      isLoading.value = false
    }
  }

  async function removeInvoice(id: string): Promise<boolean> {
    try {
      await deleteInvoice(id)
      invoices.value = invoices.value.filter(inv => inv.id !== id)
      return true
    }
    catch (err: unknown) {
      const fetchError = err as { data?: { detail?: string }, message?: string }
      toast.add({
        title: 'Delete failed',
        description: fetchError?.data?.detail ?? fetchError?.message ?? 'Could not delete invoice.',
        color: 'error',
        icon: 'i-lucide-alert-circle'
      })
      return false
    }
  }

  return {
    invoices,
    isLoading,
    error,
    fetchInvoices,
    removeInvoice
  }
}
