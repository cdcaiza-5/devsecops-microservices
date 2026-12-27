public void deleteInvoice(User user, Long invoiceId) {
    Invoice invoice = invoiceRepository.findById(invoiceId).orElseThrow();
    invoiceRepository.delete(invoice);
}
