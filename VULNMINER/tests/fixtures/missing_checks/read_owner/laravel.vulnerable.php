<?php
public function show(Request $request, int $id)
{
    $invoice = Invoice::findOrFail($id);
    return response()->json($invoice);
}
