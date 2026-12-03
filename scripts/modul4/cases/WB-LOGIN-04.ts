import { assert, controller, makeRequest, makeResponse, prisma, runCase, unlockRateLimiter } from '../harness';

void runCase('WB-LOGIN-04', 'processLogin rejects wrong password and records failure', async () => {
    unlockRateLimiter();
    (prisma.user as any).findFirst = async () => ({ id: 7, email: 'member@example.com', name: 'Member', avatar: null, password: 'correct-password', verified: true, banned: false });
    const res = makeResponse();
    await controller.processLogin(makeRequest({ body: { email: 'member@example.com', password: 'wrong-password' } }), res);
    assert(res.statusCode === 401, `expected HTTP 401, got ${res.statusCode}`);
    assert(res.body?.attemptsLeft === 4, `expected attemptsLeft 4, got ${res.body?.attemptsLeft}`);
});
