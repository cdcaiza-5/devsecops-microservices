public String login(String email, String password) {
    Invoice invoice = invoiceRepository.findByEmail(email).orElseThrow();
    return jwtService.generateToken(invoice.getId());
}
