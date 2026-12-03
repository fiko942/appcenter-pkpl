Cypress.Commands.add('stubMemberSession', (authenticated = true) => {
  cy.intercept('GET', '**/member/api/session', {
    statusCode: 200,
    body: authenticated
      ? { authenticated: true, user: { name: 'Wiji Fiko Teren', email: 'testuser@ziqva.com' } }
      : { authenticated: false },
  }).as('session');
});
