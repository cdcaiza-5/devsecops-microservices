app.post('/admin/invoices/:id/approve', auth, async (req, res) => {
  await Invoice.updateOne({ _id: req.params.id }, { status: 'approved' });
  res.json({ ok: true });
});
