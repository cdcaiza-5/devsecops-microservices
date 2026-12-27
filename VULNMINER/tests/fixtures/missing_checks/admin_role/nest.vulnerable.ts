@Post('admin/invoices/:id/approve')
@UseGuards(JwtAuthGuard)
approve(@Param('id') id: string) {
  return this.invoicesService.approve(id);
}
