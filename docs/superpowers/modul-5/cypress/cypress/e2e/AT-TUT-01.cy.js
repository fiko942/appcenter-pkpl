// AT-TUT-01 — Traceability: RQ-MEM-008, FS-MEM-008, TCond-MEM-023, CI-MEM-030/031
// Scenario: a member searches the tutorial catalog and sees only the matching software tutorial.
describe('AT-TUT-01 Tutorial Hub', () => {
  beforeEach(() => {
    cy.stubMemberSession(true);
    cy.intercept('GET', '**/member/api/tutorials', {
      statusCode: 200,
      body: { status: 'success', data: { products: [
        { id: 1, name: 'Win Tool', has_tutorials: true, category_name: 'Automation' },
        { id: 2, name: 'Mac Tool', has_tutorials: true, category_name: 'Automation' },
      ] } },
    }).as('tutorials');
  });

  it('01 lists tutorial software in the catalog', () => {
    cy.visit('/#/member/tutorials');
    cy.wait('@tutorials');
    cy.contains('Win Tool').should('be.visible');
    cy.contains('Mac Tool').should('be.visible');
    cy.screenshot('AT-TUT-01-list');
  });

  it('02 searches Win and filters the catalog', () => {
    cy.visit('/#/member/tutorials');
    cy.wait('@tutorials');
    cy.get('input[placeholder="Cari software atau tutorial..."]').first().type('Win');
    cy.contains('Win Tool').should('be.visible');
    cy.contains('Mac Tool').should('not.exist');
    cy.screenshot('AT-TUT-01-search-win');
  });
});
