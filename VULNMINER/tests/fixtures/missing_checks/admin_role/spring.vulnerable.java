@PostMapping("/admin/invoices/{id}/approve")
public ResponseEntity<Void> approve(@PathVariable Long id) {
    invoiceService.approve(id);
    return ResponseEntity.noContent().build();
}
