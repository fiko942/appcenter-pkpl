import { assert, controller, makeRequest, makeResponse, prisma, runCase, unlockRateLimiter } from '../harness';

void runCase('WB-FORGOT-01', 'apiSendForgotPasswordOtp rejects unregistered email', async () => {
    unlockRateLimiter();
    (prisma.user as any).findFirst = async () => null;
    const res = makeResponse();
    await controller.apiSendForgotPasswordOtp(makeRequest({ body: { email: 'missing@example.com' } }), res);
    assert(res.statusCode === 404, `expected HTTP 404, got ${res.statusCode}`);
});
