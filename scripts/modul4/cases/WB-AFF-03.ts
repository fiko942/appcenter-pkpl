import { assert, authSession, controller, makeRequest, makeResponse, prisma, runCase } from '../harness';

void runCase('WB-AFF-03', 'apiUpdateAffiliatePayout rejects missing affiliate data', async () => {
    (prisma.affiliate_member as any).findFirst = async () => null;
    const res = makeResponse();
    await controller.apiUpdateAffiliatePayout(makeRequest({ session: authSession(), body: { bank_name: 'BCA', no_rek: '123456', owner_name: 'Member' } }), res);
    assert(res.statusCode === 404, `expected HTTP 404, got ${res.statusCode}`);
});
