/**
 * Shared formatting utilities for dates and currency values.
 * Use this composable instead of duplicating format functions across components.
 */
export function useFormatters() {
  function formatCurrency(amount: number, currency: string): string {
    return new Intl.NumberFormat('de-DE', {
      style: 'currency',
      currency: currency || 'EUR'
    }).format(amount)
  }

  function formatDate(dateStr: string): string {
    return new Date(dateStr).toLocaleDateString('de-DE')
  }

  function formatDateTime(dateStr: string): string {
    return new Date(dateStr).toLocaleString('de-DE', {
      dateStyle: 'short',
      timeStyle: 'short'
    })
  }

  return {
    formatCurrency,
    formatDate,
    formatDateTime
  }
}
