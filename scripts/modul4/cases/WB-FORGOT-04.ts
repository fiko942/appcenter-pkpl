import { assert, controller, makeRequest, makeResponse, mockSendEmail, prisma, runCase, unlockRateLimiter } from '../harness';

void runCase('WB-FORGOT-04', 'apiResetPassword updates password and marks OTP used', async () => {
    unlockRateLimiter();
    let tokenUpdate: any;
    let userUpdate: any;
    (prisma.reset_password as any).findFirst = async () => ({ id: 21 });
    (prisma.user as any).findFirst = async () => ({ id: 7, name: 'Member', email: 'member@example.com' });
    (prisma.reset_password as any).update = async (args: any) => { tokenUpdate = args; return {}; };
    (prisma.user as any).update = async (args: any) => { userUpdate = args; return {}; };
    mockSendEmail(async () => ({ ok: true }));
    const res = makeResponse();
    await controller.apiResetPassword(makeRequest({ body: { email: 'member@example.com', otp: '123456', new_password: 'new-secret', confirm_password: 'new-secret' } }), res);
    assert(res.body?.status === 'success', 'expected successful password reset');
    assert(tokenUpdate?.data?.is_taked === true, 'expected OTP marked as used');
    assert(userUpdate?.data?.password === 'new-secret' && userUpdate?.data?.verified === true, 'expected password updated and verified');
});
