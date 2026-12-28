<?php
public function deleteInvoice(User $user, int $invoiceId): void
{
    $invoice = Invoice::findOrFail($invoiceId);
    if ($invoice->user_id !== $user->id) {
        abort(403);
    }
    $invoice->delete();
}
