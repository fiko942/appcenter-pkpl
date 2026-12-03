import { assert, controller, makeRequest, makeResponse, prisma, runCase, unlockRateLimiter } from '../harness';

void runCase('WB-REG-02', 'processRegister rejects duplicate email', async () => {
    unlockRateLimiter();
    (prisma.user as any).findFirst = async () => ({ id: 9, email: 'new@example.com' });
    const res = makeResponse();
    await controller.processRegister(makeRequest({ body: { name: 'New Member', email: 'new@example.com', password: 'secret', confirm_password: 'secret', whatsapp: '08123456789', otp: '123456' } }), res);
    assert(res.statusCode === 400, `expected HTTP 400, got ${res.statusCode}`);
    assert(String(res.body?.message || '').includes('sudah terdaftar'), 'expected duplicate email message');
});
