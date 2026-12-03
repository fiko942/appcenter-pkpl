import { assert, authSession, controller, makeRequest, makeResponse, prisma, runCase } from '../harness';

void runCase('WB-PROFIL-01', 'apiGetProfile returns profile and statistics', async () => {
    (prisma.user as any).findFirst = async () => ({ id: 7, name: 'Member', email: 'member@example.com', whatsapp: '08123456789', company: 'Ziqva', verified: true, avatar: null, created: 1700000000 });
    (prisma.order_list as any).count = async () => 2;
    (prisma.token_device_activation as any).count = async () => 3;
    const res = makeResponse();
    await controller.apiGetProfile(makeRequest({ session: authSession() }), res);
    assert(res.body?.status === 'success', 'expected successful profile response');
    assert(res.body?.data?.stats?.total_orders === 2 && res.body.data.stats.total_licenses === 3, 'expected profile statistics');
    assert(res.body?.data?.user?.email === 'member@example.com', 'expected profile email');
});
