import { assert, authSession, controller, downloadService, makeRequest, makeResponse, prisma, runCase, sftpService } from '../harness';

void runCase('WB-DL-03', 'apiGetDownloads handles limit zero and filter counts', async () => {
    (prisma.products as any).findMany = async () => [
        { id: 1, name: 'Win Tool', description: 'Windows utility', category_ids: '[1]', category_id: 1, installer_files: { windows: ['win.exe'], mac: [] }, tutorials: '[]' },
        { id: 2, name: 'Mac Tool', description: 'macOS utility', category_ids: '[1]', category_id: 1, installer_files: { windows: [], mac: ['mac.dmg'] }, tutorials: '[]' },
        { id: 3, name: 'Guide Tool', description: 'Tutorial utility', category_ids: '[1]', category_id: 1, installer_files: { windows: [], mac: [] }, tutorials: '[{"title":"Start"}]' },
    ];
    (prisma.categories as any).findMany = async () => [{ id: 1, name: 'Tools', slug: 'tools', icon: null }];
    (downloadService as any).getFiles = async () => [];
    (sftpService as any).parseInstallerFiles = (value: any) => value;
    const res = makeResponse();
    await controller.apiGetDownloads(makeRequest({ session: authSession(), query: { limit: '0', filter: 'all' } }), res);
    assert(res.body?.data?.products?.length === 3, 'expected all products when limit is zero');
    assert(res.body?.data?.pagination?.totalFiltered === 3 && res.body.data.pagination.totalPages === 1, 'expected limit-zero pagination totals');
    assert(res.body?.data?.pagination?.counts?.win === 1 && res.body.data.pagination.counts.mac === 1 && res.body.data.pagination.counts.tutorial === 1, 'expected win/mac/tutorial counts');
});
