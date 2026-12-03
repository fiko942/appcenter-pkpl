import { assert, controller, makeRequest, makeResponse, prisma, runCase, securityRateLimiter, unlockRateLimiter } from '../harness';

void runCase('WB-REG-03', 'processRegister rejects invalid OTP', async () => {
    unlockRateLimiter();
    (securityRateLimiter as any).recordFailure = () => ({ isLocked: false, remainingSeconds: 0, attemptsLeft: 3 });
    (prisma.user as any).findFirst = async () => null;
    (prisma.verification_token as any).findFirst = async () => null;
    const res = makeResponse();
    await controller.processRegister(makeRequest({ body: { name: 'New Member', email: 'new@example.com', password: 'secret', confirm_password: 'secret', whatsapp: '08123456789', otp: '000000' } }), res);
    assert(res.statusCode === 400, `expected HTTP 400, got ${res.statusCode}`);
    assert(res.body?.attemptsLeft === 3, `expected attemptsLeft 3, got ${res.body?.attemptsLeft}`);
});
