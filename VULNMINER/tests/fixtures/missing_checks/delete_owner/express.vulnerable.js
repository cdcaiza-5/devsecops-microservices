router.delete('/invoices/:id', auth, async (req, res) => {
  await Invoice.deleteOne({ _id: req.params.id });
  res.status(204).end();
});
