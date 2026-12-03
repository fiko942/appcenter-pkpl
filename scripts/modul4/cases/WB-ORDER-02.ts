import { assert, authSession, controller, makeRequest, makeResponse, prisma, runCase } from '../harness';

void runCase('WB-ORDER-02', 'processCreateOrder rejects missing or inactive product', async () => {
    (prisma.products as any).findFirst = async () => null;
    const res = makeResponse();
    await controller.processCreateOrder(makeRequest({ session: authSession(), body: { product_id: 99, duration: 2 } }), res);
    assert(res.statusCode === 400, `expected HTTP 400, got ${res.statusCode}`);
    assert(String(res.body?.message || '').includes('Produk'), 'expected product not found message');
});
