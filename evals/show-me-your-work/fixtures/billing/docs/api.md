# Billing API

Base URL: `https://api.example-shop.com/billing`

Partners call these endpoints from their own systems to fetch invoices for their customers.
Auth: partner API key in `X-Api-Key`.

| Method | Path | Notes |
|---|---|---|
| GET | /v1/invoices/:id | |
| GET | /v1/invoices?customer_id= | |
| POST | /v1/invoices | internal only |
| POST | /v1/charges | internal only |
