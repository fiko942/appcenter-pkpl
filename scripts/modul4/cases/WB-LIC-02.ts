import { assert, authSession, controller, makeRequest, makeResponse, prisma, runCase } from '../harness';

void runCase('WB-LIC-02', 'apiUpdateMachineId rejects license not owned by member', async () => {
    (prisma.token_device_activation as any).findFirst = async () => null;
    const res = makeResponse();
    await controller.apiUpdateMachineId(makeRequest({ session: authSession(), body: { token_id: 1, new_hwid: 'HWID-NEW' } }), res);
    assert(res.statusCode === 404, `expected HTTP 404, got ${res.statusCode}`);
});
