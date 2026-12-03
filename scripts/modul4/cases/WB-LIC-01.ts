import { assert, authSession, controller, makeRequest, makeResponse, runCase } from '../harness';

void runCase('WB-LIC-01', 'apiUpdateMachineId rejects too-short HWID', async () => {
    const res = makeResponse();
    await controller.apiUpdateMachineId(makeRequest({ session: authSession(), body: { token_id: 1, new_hwid: 'ab' } }), res);
    assert(res.statusCode === 400, `expected HTTP 400, got ${res.statusCode}`);
});
