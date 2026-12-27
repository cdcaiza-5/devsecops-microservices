public void deleteInvoice(User user, Long invoiceId) {
    Invoice invoice = invoiceRepository.findById(invoiceId).orElseThrow();
    if (!invoice.getOwnerId().equals(user.getId())) {
        throw new AccessDeniedException("not the owner");
    }
    invoiceRepository.delete(invoice);
}
