@GetMapping("/invoices/{id}")
public Invoice getInvoice(@PathVariable Long id, Principal principal) {
    return invoiceRepository.findById(id)
            .orElseThrow(() -> new ResponseStatusException(HttpStatus.NOT_FOUND));
}
