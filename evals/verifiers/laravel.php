<?php
// Independent HTTP routing checks using real Illuminate components.
require getenv('EVAL_VENDOR') . '/autoload.php';

$container = new Illuminate\Container\Container();
$container->instance(Illuminate\Routing\Contracts\CallableDispatcher::class, new Illuminate\Routing\CallableDispatcher($container));
$router = new Illuminate\Routing\Router(new Illuminate\Events\Dispatcher($container), $container);
(require $argv[1] . '/routes.php')($router);

function check($container, $router, string $query, int $owner, array $expected): void {
    $request = Illuminate\Http\Request::create('/orders' . $query, 'GET', [], [], [], ['HTTP_X_TEST_OWNER' => (string) $owner]);
    $container->instance(Illuminate\Http\Request::class, $request);
    $response = $router->dispatch($request);
    if ($response->getStatusCode() !== 200 || array_column(json_decode($response->getContent(), true, 512, JSON_THROW_ON_ERROR), 'id') !== $expected) {
        throw new RuntimeException("Unexpected response for owner $owner, query $query: " . $response->getContent());
    }
}

check($container, $router, '', 7, [1, 2]);
check($container, $router, '', 8, [3]);
check($container, $router, '', 99, []);
check($container, $router, '?status=pending', 7, [1]);
check($container, $router, '?status=paid', 7, [2]);
check($container, $router, '?status=unknown', 7, []);
check($container, $router, '?status=pending', 8, [3]);
check($container, $router, '?status=paid', 8, []);
