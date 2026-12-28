public String login(String email, String password) {
    Invoice invoice = invoiceRepository.findByEmail(email).orElseThrow();
    if (!passwordEncoder.matches(password, invoice.getPasswordHash())) {
        throw new BadCredentialsException("invalid credentials");
    }
    return jwtService.generateToken(invoice.getId());
}
