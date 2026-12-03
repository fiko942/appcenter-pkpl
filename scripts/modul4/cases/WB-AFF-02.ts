import { assert, authSession, controller, makeRequest, makeResponse, runCase } from '../harness';

void runCase('WB-AFF-02', 'apiUpdateAffiliatePayout rejects missing payout fields', async () => {
    const res = makeResponse();
    await controller.apiUpdateAffiliatePayout(makeRequest({ session: authSession(), body: { bank_name: 'BCA' } }), res);
    assert(res.statusCode === 400, `expected HTTP 400, got ${res.statusCode}`);
});
