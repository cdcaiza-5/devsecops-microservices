router.get('/invoices/:id', auth, async (req, res) => {
  const invoice = await Invoice.findById(req.params.id);
  if (!invoice || String(invoice.userId) !== req.user.id) return res.status(404).end();
  res.json(invoice);
});
