import { assert, authSession, controller, makeRequest, makeResponse, prisma, runCase } from '../harness';

void runCase('WB-AFF-04', 'apiUpdateAffiliatePayout updates trimmed payout data', async () => {
    let updateData: any;
    (prisma.affiliate_member as any).findFirst = async () => ({ id: 3 });
    (prisma.affiliate_member as any).update = async ({ data }: any) => { updateData = data; return {}; };
    const res = makeResponse();
    await controller.apiUpdateAffiliatePayout(makeRequest({ session: authSession(), body: { bank_name: ' BCA ', no_rek: ' 123456 ', owner_name: ' Member ' } }), res);
    assert(res.body?.status === 'success', 'expected successful payout update');
    assert(updateData?.payout_bank_name === 'BCA' && updateData?.payout_no_rek === '123456' && updateData?.payout_name === 'Member', 'expected trimmed payout fields');
});
