@GetMapping("/invoices")
public List<Invoice> list(@RequestParam int size) {
    return invoiceRepository.findAll(PageRequest.of(0, size)).getContent();
}
