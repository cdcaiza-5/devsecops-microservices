router.patch('/invoices/:id', auth, async (req, res) => {
  const invoice = await Invoice.findOne({ _id: req.params.id, userId: req.user.id });
  const { name, description } = req.body;
  Object.assign(invoice, { name, description });
  await invoice.save();
  res.json(invoice);
});
