app.post('/webhooks/invoices', express.json(), async (req, res) => {
  await Invoice.updateOne({ reference: req.body.reference }, { status: req.body.status });
  res.sendStatus(200);
});
