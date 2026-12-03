import { assert, authSession, controller, makeRequest, makeResponse, prisma, runCase } from '../harness';

void runCase('WB-LIC-04', 'apiUpdateMachineId enforces HWID cooldown', async () => {
    const now = Math.floor(Date.now() / 1000);
    (prisma.token_device_activation as any).findFirst = async () => ({ id: 1, order_id: 10, product: 'Tool', duration: 43800, taked_at: 0 });
    (prisma.device as any).findFirst = async () => ({ id: 5, machine_id: 'HWID-OLD' });
    (prisma.device_hwid_history as any).findMany = async () => [{ created_at: now - 60 }];
    const res = makeResponse();
    await controller.apiUpdateMachineId(makeRequest({ session: authSession(), body: { token_id: 1, new_hwid: 'HWID-NEW' } }), res);
    assert(res.statusCode === 429, `expected HTTP 429, got ${res.statusCode}`);
    assert(res.body?.cooldownSecondsRemaining > 0, 'expected positive cooldown remaining');
});
