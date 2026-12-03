import { assert, authSession, controller, makeRequest, makeResponse, mockGoqrisConfig, prisma, runCase } from '../harness';

void runCase('WB-ORDER-04', 'processCreateOrder creates pending paid order', async () => {
    let orderData: any;
    mockGoqrisConfig();
    (prisma.products as any).findFirst = async () => ({ id: 2, product_id: 102, name: 'Paid Tool', price: 100000, is_discount: false, discount_percent: 0, is_bundle: false });
    (prisma.order_list as any).create = async ({ data }: any) => { orderData = data; return { id: 302 }; };
    const res = makeResponse();
    await controller.processCreateOrder(makeRequest({ session: authSession(), body: { product_id: 2, duration: 2 } }), res);
    assert(res.body?.status === 'success' && res.body?.is_free === false, 'expected pending paid order success');
    assert(res.body?.redirect === '/member/orders/302/pay', `expected pay redirect, got ${res.body?.redirect}`);
    assert(orderData?.status === 'PENDING' && orderData?.total_amount === 200000, 'expected pending order with duration total');
});
