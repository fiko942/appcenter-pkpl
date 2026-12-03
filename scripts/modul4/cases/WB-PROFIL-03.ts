import { assert, authSession, controller, makeRequest, makeResponse, prisma, runCase } from '../harness';

void runCase('WB-PROFIL-03', 'apiUpdateProfile updates profile and session name', async () => {
    let updateData: any;
    (prisma.user as any).findFirst = async () => ({ id: 7, email: 'member@example.com' });
    (prisma.user as any).update = async ({ data }: any) => { updateData = data; return {}; };
    const session = authSession();
    const res = makeResponse();
    await controller.apiUpdateProfile(makeRequest({ session, body: { name: ' New Name ', whatsapp: ' 08123456789 ', company: ' Ziqva ' } }), res);
    assert(res.body?.status === 'success', 'expected successful profile update');
    assert(updateData?.name === 'New Name' && updateData?.whatsapp === '08123456789' && updateData?.company === 'Ziqva', 'expected trimmed profile fields');
    assert(session.userName === 'New Name', 'expected session name updated');
});
