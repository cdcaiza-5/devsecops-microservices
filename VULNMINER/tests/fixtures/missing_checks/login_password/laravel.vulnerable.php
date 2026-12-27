<?php
public function login(string $email, string $password): ?string
{
    $invoice = Invoice::where('email', $email)->first();
    return $invoice ? $invoice->createToken('api')->plainTextToken : null;
}
