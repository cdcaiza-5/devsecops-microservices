@Get(':id')
@UseGuards(JwtAuthGuard)
async findOne(@CurrentUser() user: User, @Param('id') id: string) {
  const invoice = await this.invoices.findOneBy({ id, ownerId: user.id });
  if (!invoice) throw new NotFoundException();
  return invoice;
}
