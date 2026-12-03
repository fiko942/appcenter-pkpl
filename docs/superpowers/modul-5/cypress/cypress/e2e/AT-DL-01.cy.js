// AT-DL-01 — Traceability: RQ-MEM-006, FS-MEM-006, TCond-MEM-017, CI-MEM-023/024
// Scenario: a member searches the Download Center and sees only matching Windows software.
describe('AT-DL-01 Download Center', () => {
  const all = [
    { id: 1, name: 'Win Tool', description: 'Windows automation tool', category_name: 'Automation', installer_files: { windows: [{ filename: 'win-tool.exe' }], mac: [] }, tutorials: '[]' },
    { id: 2, name: 'Mac Tool', description: 'macOS automation tool', category_name: 'Automation', installer_files: { windows: [], mac: [{ filename: 'mac-tool.dmg' }] }, tutorials: '[]' },
  ];
  beforeEach(() => {
    cy.stubMemberSession(true);
    cy.intercept('GET', '**/member/api/downloads*', (req) => {
      const url = new URL(req.url);
      const search = (url.searchParams.get('search') || '').toLowerCase();
      const filter = url.searchParams.get('filter') || 'all';
      let products = all.filter((p) => p.name.toLowerCase().includes(search));
      if (filter === 'win') products = products.filter((p) => p.installer_files.windows.length > 0);
      if (filter === 'mac') products = products.filter((p) => p.installer_files.mac.length > 0);
      req.reply({ status: 'success', data: { products, files: [], pagination: { page: 1, totalFiltered: products.length, totalPages: 1, counts: { all: 2, win: 1, mac: 1, tutorial: 0 } } } });
    }).as('downloads');
  });

  it('01 lists downloadable software for an authenticated member', () => {
    cy.visit('/#/member/downloads');
    cy.wait('@downloads');
    cy.contains('Win Tool').should('be.visible');
    cy.contains('Mac Tool').should('be.visible');
    cy.screenshot('AT-DL-01-list');
  });

  it('02 searches Win and hides non-matching software', () => {
    cy.visit('/#/member/downloads');
    cy.wait('@downloads');
    cy.get('input[placeholder="Cari nama software..."]').type('Win');
    cy.wait('@downloads');
    cy.contains('Win Tool').should('be.visible');
    cy.contains('Mac Tool').should('not.exist');
    cy.screenshot('AT-DL-01-search-win');
  });
});
