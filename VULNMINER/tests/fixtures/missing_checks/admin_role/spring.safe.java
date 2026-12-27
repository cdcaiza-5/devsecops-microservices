@PostMapping("/admin/invoices/{id}/approve")
@PreAuthorize("hasRole('ADMIN')")
public ResponseEntity<Void> approve(@PathVariable Long id) {
    invoiceService.approve(id);
    return ResponseEntity.noContent().build();
}
