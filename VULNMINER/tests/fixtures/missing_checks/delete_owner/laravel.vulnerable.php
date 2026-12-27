<?php
public function deleteInvoice(User $user, int $invoiceId): void
{
    $invoice = Invoice::findOrFail($invoiceId);
    $invoice->delete();
}
