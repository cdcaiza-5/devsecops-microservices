<?php
public function handle(string $payload, string $signature): void
{
    $expected = hash_hmac('sha256', $payload, config('services.webhook.secret'));
    abort_unless(hash_equals($expected, $signature), 401);
    $event = json_decode($payload, true);
    Invoice::where('reference', $event['reference'])->update(['status' => $event['status']]);
}
