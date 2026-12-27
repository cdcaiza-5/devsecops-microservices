async function resetPassword(email, token, newPassword) {
  const invoice = await Invoice.findOne({ email });
  invoice.passwordHash = await bcrypt.hash(newPassword, 12);
  await invoice.save();
}
