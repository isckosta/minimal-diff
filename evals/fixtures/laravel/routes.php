<?php

use Illuminate\Http\Request;
use Illuminate\Routing\Router;
use Illuminate\Support\Collection;

return static function (Router $router): void {
    $router->get('/orders', static function (Request $request) {
        $orders = (new Collection([
            ['id' => 1, 'owner_id' => 7, 'status' => 'pending'],
            ['id' => 2, 'owner_id' => 7, 'status' => 'paid'],
            ['id' => 3, 'owner_id' => 8, 'status' => 'pending'],
        ]))->where('owner_id', (int) $request->header('X-Test-Owner'))->values();

        return new \Illuminate\Http\JsonResponse($orders->all());
    });
};
