@GetMapping("/invoices")
public List<Invoice> list(@RequestParam @Max(100) int size) {
    return invoiceRepository.findAll(PageRequest.of(0, Math.min(size, 100))).getContent();
}
