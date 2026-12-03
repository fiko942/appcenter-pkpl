import { assert, controller, makeRequest, makeResponse, runCase } from '../harness';

void runCase('WB-DL-01', 'apiGetDownloads rejects unauthenticated session', async () => {
    const res = makeResponse();
    await controller.apiGetDownloads(makeRequest({ session: {} }), res);
    assert(res.statusCode === 401, `expected HTTP 401, got ${res.statusCode}`);
});
