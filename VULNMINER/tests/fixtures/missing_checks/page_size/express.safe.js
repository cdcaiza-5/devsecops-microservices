router.get('/invoices', async (req, res) => {
  const limit = Math.min(Number(req.query.limit) || 20, 100);
  res.json(await Invoice.find().limit(limit));
});
