import { assert, controller, makeRequest, makeResponse, prisma, runCase, securityRateLimiter } from '../harness';

void runCase('WB-LOGIN-03', 'processLogin rejects locked account before Prisma query', async () => {
    let checks = 0;
    (securityRateLimiter as any).check = () => (++checks === 1
        ? { isLocked: false, remainingSeconds: 0, attemptsLeft: 5 }
        : { isLocked: true, remainingSeconds: 120, attemptsLeft: 0 });
    (prisma.user as any).findFirst = async () => { throw new Error('Prisma should not be queried'); };
    const res = makeResponse();
    await controller.processLogin(makeRequest({ body: { email: 'member@example.com', password: 'secret' } }), res);
    assert(checks === 2, `expected 2 limiter checks, got ${checks}`);
    assert(res.statusCode === 429, `expected HTTP 429, got ${res.statusCode}`);
});
