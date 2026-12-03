import { assert, controller, makeRequest, makeResponse, prisma, runCase, securityRateLimiter, unlockRateLimiter } from '../harness';

void runCase('WB-FORGOT-03', 'apiResetPassword rejects invalid OTP', async () => {
    unlockRateLimiter();
    (securityRateLimiter as any).recordFailure = () => ({ isLocked: false, remainingSeconds: 0, attemptsLeft: 2 });
    (prisma.reset_password as any).findFirst = async () => null;
    const res = makeResponse();
    await controller.apiResetPassword(makeRequest({ body: { email: 'member@example.com', otp: '000000', new_password: 'new-secret', confirm_password: 'new-secret' } }), res);
    assert(res.statusCode === 400, `expected HTTP 400, got ${res.statusCode}`);
    assert(res.body?.attemptsLeft === 2, `expected attemptsLeft 2, got ${res.body?.attemptsLeft}`);
});
