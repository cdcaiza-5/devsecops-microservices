@Post('admin/invoices/:id/approve')
@UseGuards(JwtAuthGuard, RolesGuard)
@Roles('admin')
approve(@Param('id') id: string) {
  return this.invoicesService.approve(id);
}
