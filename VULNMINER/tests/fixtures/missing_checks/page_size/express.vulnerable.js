router.get('/invoices', async (req, res) => {
  const limit = Number(req.query.limit);
  res.json(await Invoice.find().limit(limit));
});
