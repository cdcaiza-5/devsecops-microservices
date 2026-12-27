async function resetPassword(email, token, newPassword) {
  const invoice = await Invoice.findOne({ email, resetTokenHash: hashToken(token), resetExpires: { $gt: Date.now() } });
  if (!invoice) throw new Error('invalid token');
  invoice.passwordHash = await bcrypt.hash(newPassword, 12);
  await invoice.save();
}
