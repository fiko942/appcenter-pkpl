import { assert, controller, makeRequest, makeResponse, prisma, runCase, securityRateLimiter } from '../harness';

void runCase('WB-LOGIN-02', 'processLogin rejects locked IP before Prisma query', async () => {
    (securityRateLimiter as any).check = () => ({ isLocked: true, remainingSeconds: 60, attemptsLeft: 0 });
    (prisma.user as any).findFirst = async () => { throw new Error('Prisma should not be queried'); };
    const res = makeResponse();
    await controller.processLogin(makeRequest({ body: { email: 'member@example.com', password: 'secret' } }), res);
    assert(res.statusCode === 429, `expected HTTP 429, got ${res.statusCode}`);
});
