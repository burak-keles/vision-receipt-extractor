/**
 * Reusable delete confirmation logic.
 * Manages the confirmation modal state and the async delete operation.
 */
export function useDeleteConfirm<T>(
  deleteFn: (item: T) => Promise<void>,
  onSuccess?: (item: T) => void
) {
  const toast = useToast()

  const itemToDelete = ref<T | null>(null)
  const showConfirm = ref(false)
  const isDeleting = ref(false)

  function requestDelete(item: T) {
    itemToDelete.value = item
    showConfirm.value = true
  }

  function cancelDelete() {
    showConfirm.value = false
    itemToDelete.value = null
  }

  async function confirmDelete() {
    if (!itemToDelete.value) return
    const item = itemToDelete.value
    isDeleting.value = true
    try {
      await deleteFn(item)
      onSuccess?.(item)
    }
    catch (err: unknown) {
      const fetchError = err as { data?: { detail?: string }, message?: string }
      toast.add({
        title: 'Delete failed',
        description: fetchError?.data?.detail ?? fetchError?.message ?? 'Could not delete item.',
        color: 'error',
        icon: 'i-lucide-alert-circle'
      })
    }
    finally {
      isDeleting.value = false
      showConfirm.value = false
      itemToDelete.value = null
    }
  }

  return {
    itemToDelete: itemToDelete as Readonly<typeof itemToDelete>,
    showConfirm,
    isDeleting,
    requestDelete,
    cancelDelete,
    confirmDelete
  }
}
