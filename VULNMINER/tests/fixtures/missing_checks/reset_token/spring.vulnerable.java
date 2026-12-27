public void resetPassword(String email, String token, String newPassword) {
    Invoice invoice = invoiceRepository.findByEmail(email).orElseThrow();
    invoice.setPasswordHash(passwordEncoder.encode(newPassword));
}
