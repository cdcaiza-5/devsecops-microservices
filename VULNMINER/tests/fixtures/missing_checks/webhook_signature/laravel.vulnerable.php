<?php
public function handle(string $payload, string $signature): void
{
    $event = json_decode($payload, true);
    Invoice::where('reference', $event['reference'])->update(['status' => $event['status']]);
}
