export interface InvoiceItem {
  id: string
  description: string
  price: number
}

export interface Invoice {
  id: string
  vendor_name: string
  date: string
  total_amount: number
  tax_amount: number
  currency: string
  image_filename: string
  original_filename: string
  created_at: string
  items: InvoiceItem[]
}

export interface InvoiceListItem {
  id: string
  vendor_name: string
  date: string
  total_amount: number
  currency: string
  original_filename: string
  created_at: string
  item_count: number
}

export interface InvoiceListResponse {
  invoices: InvoiceListItem[]
  total: number
}

export interface InvoiceItemUpdate {
  id?: string
  description: string
  price: number
}

export interface InvoiceUpdate {
  vendor_name: string
  date: string
  total_amount: number
  tax_amount: number
  currency: string
  items: InvoiceItemUpdate[]
}

export interface ModelsResponse {
  models: string[]
  default: string
}
