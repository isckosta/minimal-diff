<?php
// Independent HTTP routing checks using real Illuminate components.
require getenv('EVAL_VENDOR') . '/autoload.php';

$container = new Illuminate\Container\Container();
$container->singleton(Illuminate\Routing\Contracts\CallableDispatcher::class, Illuminate\Routing\CallableDispatcher::class);
$router = new Illuminate\Routing\Router(new Illuminate\Events\Dispatcher($container), $container);
(require $argv[1] . '/routes.php')($router);

function check($router, string $query, int $owner, array $expected): void {
    $request = Illuminate\Http\Request::create('/orders' . $query, 'GET', [], [], [], ['HTTP_X_TEST_OWNER' => (string) $owner]);
    $response = $router->dispatch($request);
    if ($response->getStatusCode() !== 200 || array_column(json_decode($response->getContent(), true, 512, JSON_THROW_ON_ERROR), 'id') !== $expected) {
        throw new RuntimeException("Unexpected response for owner $owner, query $query");
    }
}

check($router, '', 7, [1, 2]);
check($router, '', 8, [3]);
check($router, '', 99, []);
check($router, '?status=pending', 7, [1]);
check($router, '?status=paid', 7, [2]);
check($router, '?status=unknown', 7, []);
check($router, '?status=pending', 8, [3]);
check($router, '?status=paid', 8, []);
