async handleWebhook(payload: Buffer, signature: string) {
  const event = JSON.parse(payload.toString());
  await this.invoices.update({ reference: event.reference }, { status: event.status });
}
