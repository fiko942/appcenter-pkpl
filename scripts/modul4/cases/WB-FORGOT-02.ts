import { assert, controller, makeRequest, makeResponse, mockSendEmail, prisma, runCase, unlockRateLimiter } from '../harness';

void runCase('WB-FORGOT-02', 'apiSendForgotPasswordOtp stores token and sends email stub', async () => {
    unlockRateLimiter();
    let created: any;
    let sent: any;
    (prisma.user as any).findFirst = async () => ({ id: 7, name: 'Member', email: 'member@example.com', banned: false });
    (prisma.reset_password as any).findFirst = async () => null;
    (prisma.reset_password as any).create = async (args: any) => { created = args; return {}; };
    mockSendEmail(async (args: any) => { sent = args; return { ok: true }; });
    const res = makeResponse();
    await controller.apiSendForgotPasswordOtp(makeRequest({ body: { email: ' Member@Example.com ' } }), res);
    assert(res.body?.status === 'success', 'expected successful OTP dispatch');
    assert(created?.data?.email === 'member@example.com', 'expected normalized email in token record');
    assert(String(created?.data?.token || '').length === 6, 'expected 6-digit OTP token');
    assert(sent?.to === 'member@example.com', 'expected email stub called for normalized email');
});
