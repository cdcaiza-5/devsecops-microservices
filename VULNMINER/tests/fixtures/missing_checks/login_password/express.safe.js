async function login(email, password) {
  const invoice = await Invoice.findOne({ email });
  if (!invoice || !(await bcrypt.compare(password, invoice.passwordHash))) return null;
  return jwt.sign({ sub: invoice.id }, process.env.JWT_SECRET);
}
