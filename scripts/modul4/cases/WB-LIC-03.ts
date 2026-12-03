import { assert, authSession, controller, makeRequest, makeResponse, prisma, runCase } from '../harness';

void runCase('WB-LIC-03', 'apiUpdateMachineId rejects same HWID case-insensitively', async () => {
    (prisma.token_device_activation as any).findFirst = async () => ({ id: 1, order_id: 10, product: 'Tool', duration: 43800, taked_at: 0 });
    (prisma.device as any).findFirst = async () => ({ id: 5, machine_id: 'HWID-NEW' });
    const res = makeResponse();
    await controller.apiUpdateMachineId(makeRequest({ session: authSession(), body: { token_id: 1, new_hwid: 'hwid-new' } }), res);
    assert(res.statusCode === 400, `expected HTTP 400, got ${res.statusCode}`);
    assert(String(res.body?.message || '').includes('sama'), 'expected same HWID message');
});
