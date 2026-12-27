app.post('/admin/invoices/:id/approve', auth, async (req, res) => {
  if (req.user.role !== 'admin') return res.status(403).end();
  await Invoice.updateOne({ _id: req.params.id }, { status: 'approved' });
  res.json({ ok: true });
});
