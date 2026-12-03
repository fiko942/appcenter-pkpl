import { assert, controller, makeRequest, makeResponse, runCase } from '../harness';

void runCase('WB-AFF-01', 'apiUpdateAffiliatePayout rejects unauthenticated session', async () => {
    const res = makeResponse();
    await controller.apiUpdateAffiliatePayout(makeRequest({ session: {}, body: { bank_name: 'BCA', no_rek: '123', owner_name: 'Member' } }), res);
    assert(res.statusCode === 401, `expected HTTP 401, got ${res.statusCode}`);
});
