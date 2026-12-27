<?php
Route::post('/admin/invoices/{id}/approve', function (int $id) {
    Invoice::findOrFail($id)->update(['status' => 'approved']);
    return response()->noContent();
})->middleware(['auth', 'can:manage-invoices']);
