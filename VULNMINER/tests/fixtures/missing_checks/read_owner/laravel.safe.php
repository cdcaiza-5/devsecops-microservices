<?php
public function show(Request $request, int $id)
{
    $invoice = Invoice::findOrFail($id);
    $this->authorize('view', $invoice);
    return response()->json($invoice);
}
