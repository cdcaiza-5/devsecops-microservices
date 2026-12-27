async login(email: string, password: string): Promise<string> {
  const invoice = await this.invoices.findOneByOrFail({ email });
  return this.jwtService.signAsync({ sub: invoice.id });
}
