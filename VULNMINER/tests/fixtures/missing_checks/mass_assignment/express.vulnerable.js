router.patch('/invoices/:id', auth, async (req, res) => {
  const invoice = await Invoice.findOne({ _id: req.params.id, userId: req.user.id });
  Object.assign(invoice, req.body);
  await invoice.save();
  res.json(invoice);
});
