@PostMapping("/webhooks/invoices")
public void webhook(@RequestBody String payload, @RequestHeader("X-Signature") String signature) throws IOException {
    if (!signatureVerifier.isValid(payload, signature)) {
        throw new ResponseStatusException(HttpStatus.UNAUTHORIZED);
    }
    InvoiceEvent event = objectMapper.readValue(payload, InvoiceEvent.class);
    invoiceService.updateStatus(event.reference(), event.status());
}
