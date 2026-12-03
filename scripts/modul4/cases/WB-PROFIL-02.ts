import { assert, authSession, controller, makeRequest, makeResponse, runCase } from '../harness';

void runCase('WB-PROFIL-02', 'apiUpdateProfile rejects too-short name', async () => {
    const res = makeResponse();
    await controller.apiUpdateProfile(makeRequest({ session: authSession(), body: { name: 'A' } }), res);
    assert(res.statusCode === 400, `expected HTTP 400, got ${res.statusCode}`);
});
