import { assert, controller, makeRequest, makeResponse, runCase } from '../harness';

void runCase('WB-REG-01', 'processRegister rejects missing required fields', async () => {
    const res = makeResponse();
    await controller.processRegister(makeRequest({ body: { email: 'new@example.com', password: 'secret', confirm_password: 'secret', otp: '123456' } }), res);
    assert(res.statusCode === 400, `expected HTTP 400, got ${res.statusCode}`);
    assert(res.body?.status === 'error', 'expected error JSON response');
});
