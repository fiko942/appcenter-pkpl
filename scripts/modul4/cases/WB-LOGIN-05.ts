import { assert, controller, makeRequest, makeResponse, prisma, runCase, unlockRateLimiter } from '../harness';

void runCase('WB-LOGIN-05', 'processLogin normalizes email and authenticates verified member', async () => {
    unlockRateLimiter();
    let queriedEmail = '';
    (prisma.user as any).findFirst = async ({ where }: any) => {
        queriedEmail = where.email;
        return { id: 7, email: 'member@example.com', name: 'Member', avatar: null, password: 'secret', verified: true, banned: false };
    };
    const req = makeRequest({ body: { email: ' Member@Example.com ', password: 'secret' } });
    const res = makeResponse();
    await controller.processLogin(req, res);
    assert(queriedEmail === 'member@example.com', `email was not normalized: ${queriedEmail}`);
    assert(res.body?.status === 'success', 'expected successful JSON response');
    assert(req.session.isMemberAuthenticated === true, 'expected authenticated session');
});
