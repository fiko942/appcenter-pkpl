import { assert, controller, makeRequest, makeResponse, runCase } from '../harness';

void runCase('WB-LOGIN-01', 'processLogin rejects missing credentials', async () => {
    const res = makeResponse();
    await controller.processLogin(makeRequest({ body: { email: '', password: 'secret' } }), res);
    assert(res.statusCode === 400, `expected HTTP 400, got ${res.statusCode}`);
    assert(res.body?.status === 'error', 'expected error JSON response');
});
