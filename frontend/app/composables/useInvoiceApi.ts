import type { Invoice, InvoiceListResponse, InvoiceUpdate, ModelsResponse } from '~/types/invoice'

export function useInvoiceApi() {
  const config = useRuntimeConfig()
  const apiBase = config.public.apiBase as string

  async function processInvoice(file: File, model?: string): Promise<Invoice> {
    const formData = new FormData()
    formData.append('file', file)

    const url = model
      ? `${apiBase}/api/v1/invoices/process?model=${encodeURIComponent(model)}`
      : `${apiBase}/api/v1/invoices/process`

    return await $fetch<Invoice>(url, {
      method: 'POST',
      body: formData
    })
  }

  async function listInvoices(): Promise<InvoiceListResponse> {
    return await $fetch<InvoiceListResponse>(`${apiBase}/api/v1/invoices`)
  }

  async function getInvoice(id: string): Promise<Invoice> {
    return await $fetch<Invoice>(`${apiBase}/api/v1/invoices/${id}`)
  }

  async function updateInvoice(id: string, data: InvoiceUpdate): Promise<Invoice> {
    return await $fetch<Invoice>(`${apiBase}/api/v1/invoices/${id}`, {
      method: 'PUT',
      body: data
    })
  }

  async function deleteInvoice(id: string): Promise<void> {
    await $fetch(`${apiBase}/api/v1/invoices/${id}`, {
      method: 'DELETE'
    })
  }

  async function listModels(): Promise<ModelsResponse> {
    return await $fetch<ModelsResponse>(`${apiBase}/api/v1/models`)
  }

  function getImageUrl(filename: string): string {
    return `${apiBase}/uploads/${filename}`
  }

  return {
    processInvoice,
    listInvoices,
    getInvoice,
    updateInvoice,
    deleteInvoice,
    listModels,
    getImageUrl
  }
}
