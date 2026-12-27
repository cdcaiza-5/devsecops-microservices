public void resetPassword(String email, String token, String newPassword) {
    Invoice invoice = invoiceRepository.findByEmail(email).orElseThrow();
    resetTokens.consume(invoice.getId(), token);
    invoice.setPasswordHash(passwordEncoder.encode(newPassword));
}
