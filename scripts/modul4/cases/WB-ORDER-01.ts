import { assert, authSession, controller, makeRequest, makeResponse, runCase } from '../harness';

void runCase('WB-ORDER-01', 'processCreateOrder rejects invalid duration', async () => {
    const res = makeResponse();
    await controller.processCreateOrder(makeRequest({ session: authSession(), body: { product_id: 1, duration: 5 } }), res);
    assert(res.statusCode === 400, `expected HTTP 400, got ${res.statusCode}`);
    assert(String(res.body?.message || '').includes('Durasi'), 'expected invalid duration message');
});
