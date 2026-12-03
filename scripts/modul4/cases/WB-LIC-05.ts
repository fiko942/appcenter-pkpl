import { assert, authSession, controller, makeRequest, makeResponse, prisma, runCase } from '../harness';

void runCase('WB-LIC-05', 'apiUpdateMachineId creates device and history on first bind', async () => {
    let deviceData: any;
    let historyData: any;
    (prisma.token_device_activation as any).findFirst = async () => ({ id: 1, order_id: 10, product: 'Tool', duration: 43800, taked_at: 0 });
    (prisma.device as any).findFirst = async () => null;
    (prisma.device_hwid_history as any).findMany = async () => [];
    (prisma.device as any).create = async ({ data }: any) => { deviceData = data; return {}; };
    (prisma.token_device_activation as any).update = async () => ({});
    (prisma.device_hwid_history as any).create = async ({ data }: any) => { historyData = data; return {}; };
    const res = makeResponse();
    await controller.apiUpdateMachineId(makeRequest({ session: authSession(), body: { token_id: 1, new_hwid: 'HWID-NEW' } }), res);
    assert(res.body?.status === 'success', 'expected successful HWID bind');
    assert(deviceData?.machine_id === 'HWID-NEW', 'expected device created with new HWID');
    assert(historyData?.old_hwid === '-' && historyData?.new_hwid === 'HWID-NEW', 'expected history from empty HWID to new HWID');
    assert(res.body?.data?.remainingChangesToday === 2, 'expected remaining changes today = 2');
});
