import { assert, controller, makeRequest, makeResponse, prisma, runCase, unlockRateLimiter } from '../harness';

void runCase('WB-REG-04', 'processRegister creates verified member and session', async () => {
    unlockRateLimiter();
    const tokenUpdates: any[] = [];
    (prisma.user as any).findFirst = async () => null;
    (prisma.verification_token as any).findFirst = async () => ({ id: 11 });
    (prisma.verification_token as any).update = async (args: any) => { tokenUpdates.push(args); return {}; };
    (prisma.user as any).create = async ({ data }: any) => ({ id: 8, email: data.email, name: data.name, avatar: data.avatar });
    const req = makeRequest({ body: { name: 'New Member', email: 'New@Example.com', password: 'secret', confirm_password: 'secret', whatsapp: '08123456789', otp: '123456' } });
    const res = makeResponse();
    await controller.processRegister(req, res);
    assert(res.body?.status === 'success', 'expected successful registration');
    assert(req.session.isMemberAuthenticated === true, 'expected auto-login session');
    assert(tokenUpdates[0]?.data?.is_taked === true, 'expected OTP marked as used');
    assert(tokenUpdates[1]?.data?.user_id === 8, 'expected OTP associated with new user');
});
