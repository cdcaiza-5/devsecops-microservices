@PostMapping("/webhooks/invoices")
public void webhook(@RequestBody String payload, @RequestHeader("X-Signature") String signature) throws IOException {
    InvoiceEvent event = objectMapper.readValue(payload, InvoiceEvent.class);
    invoiceService.updateStatus(event.reference(), event.status());
}
