async remove(user: User, id: string): Promise<void> {
  const invoice = await this.invoices.findOneByOrFail({ id });
  await this.invoices.remove(invoice);
}
