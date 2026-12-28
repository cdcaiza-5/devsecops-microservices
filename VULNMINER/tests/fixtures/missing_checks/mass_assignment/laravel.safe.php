<?php
public function update(Request $request, Invoice $invoice)
{
    $this->authorize('update', $invoice);
    $invoice->update($request->validate(['name' => 'required|string|max:80']));
    return $invoice;
}
