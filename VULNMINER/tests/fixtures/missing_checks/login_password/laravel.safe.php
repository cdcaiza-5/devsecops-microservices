<?php
public function login(string $email, string $password): ?string
{
    $invoice = Invoice::where('email', $email)->first();
    if (! $invoice || ! Hash::check($password, $invoice->password)) {
        return null;
    }
    return $invoice->createToken('api')->plainTextToken;
}
