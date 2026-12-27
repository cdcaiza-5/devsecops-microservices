async handleWebhook(payload: Buffer, signature: string) {
  const expected = createHmac('sha256', this.config.webhookSecret).update(payload).digest();
  if (!timingSafeEqual(expected, Buffer.from(signature, 'hex'))) throw new UnauthorizedException();
  const event = JSON.parse(payload.toString());
  await this.invoices.update({ reference: event.reference }, { status: event.status });
}
