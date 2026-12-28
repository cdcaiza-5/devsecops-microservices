@GetMapping("/invoices/{id}")
public Invoice getInvoice(@PathVariable Long id, Principal principal) {
    return invoiceRepository.findByIdAndOwnerUsername(id, principal.getName())
            .orElseThrow(() -> new ResponseStatusException(HttpStatus.NOT_FOUND));
}
