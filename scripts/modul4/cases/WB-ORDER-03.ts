import { assert, authSession, controller, makeRequest, makeResponse, prisma, runCase } from '../harness';

void runCase('WB-ORDER-03', 'processCreateOrder completes free order and creates license', async () => {
    let orderData: any;
    let licenseData: any;
    (prisma.products as any).findFirst = async () => ({ id: 1, product_id: 101, name: 'Free Tool', price: 0, is_discount: false, discount_percent: 0, is_bundle: false });
    (prisma.order_list as any).create = async ({ data }: any) => { orderData = data; return { id: 301 }; };
    (prisma.token_device_activation as any).create = async ({ data }: any) => { licenseData = data; return {}; };
    const res = makeResponse();
    await controller.processCreateOrder(makeRequest({ session: authSession(), body: { product_id: 1, duration: 2 } }), res);
    assert(res.body?.status === 'success' && res.body?.is_free === true, 'expected free order success');
    assert(orderData?.status === 'Order has been complete' && orderData?.payment === 'PAID', 'expected completed paid free order');
    assert(licenseData?.product === 'Free Tool' && licenseData?.order_id === 301, 'expected license token for free product');
});
