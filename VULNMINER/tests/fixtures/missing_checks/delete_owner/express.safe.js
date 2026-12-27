router.delete('/invoices/:id', auth, async (req, res) => {
  const result = await Invoice.deleteOne({ _id: req.params.id, userId: req.user.id });
  res.status(result.deletedCount ? 204 : 404).end();
});
