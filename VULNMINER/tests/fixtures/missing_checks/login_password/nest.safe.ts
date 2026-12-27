async login(email: string, password: string): Promise<string> {
  const invoice = await this.invoices.findOneByOrFail({ email });
  if (!(await argon2.verify(invoice.passwordHash, password))) throw new UnauthorizedException();
  return this.jwtService.signAsync({ sub: invoice.id });
}
