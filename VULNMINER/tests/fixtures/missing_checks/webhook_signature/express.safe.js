app.post('/webhooks/invoices', express.raw({ type: '*/*' }), async (req, res) => {
  const event = stripe.webhooks.constructEvent(req.body, req.headers['stripe-signature'], process.env.WEBHOOK_SECRET);
  await Invoice.updateOne({ reference: event.reference }, { status: event.status });
  res.sendStatus(200);
});
