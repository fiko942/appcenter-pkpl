import { assert, authSession, controller, downloadService, makeRequest, makeResponse, prisma, runCase, sftpService } from '../harness';

void runCase('WB-DL-02', 'apiGetDownloads applies search and Windows filter', async () => {
    (prisma.products as any).findMany = async () => [
        { id: 1, name: 'Win Tool', description: 'Windows utility', category_ids: '[1]', category_id: 1, installer_files: { windows: ['win.exe'], mac: [] }, tutorials: '[]' },
        { id: 2, name: 'Mac Tool', description: 'macOS utility', category_ids: '[1]', category_id: 1, installer_files: { windows: [], mac: ['mac.dmg'] }, tutorials: '[]' },
    ];
    (prisma.categories as any).findMany = async () => [{ id: 1, name: 'Tools', slug: 'tools', icon: null }];
    (downloadService as any).getFiles = async () => [{ name: 'win.exe', url: 'https://example.test/win.exe', date: '-', size: '1 MB', type: 'exe' }];
    (sftpService as any).parseInstallerFiles = (value: any) => value;
    const res = makeResponse();
    await controller.apiGetDownloads(makeRequest({ session: authSession(), query: { search: 'win', filter: 'win' } }), res);
    assert(res.body?.status === 'success', 'expected successful downloads response');
    assert(res.body?.data?.products?.length === 1 && res.body.data.products[0].name === 'Win Tool', 'expected only Win Tool after search/filter');
    assert(res.body?.data?.pagination?.counts?.win === 1 && res.body.data.pagination.counts.mac === 0, 'expected filter counts for searched products');
});
