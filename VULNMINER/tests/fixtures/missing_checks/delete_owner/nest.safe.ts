async remove(user: User, id: string): Promise<void> {
  const invoice = await this.invoices.findOneByOrFail({ id });
  if (invoice.ownerId !== user.id) throw new ForbiddenException();
  await this.invoices.remove(invoice);
}
