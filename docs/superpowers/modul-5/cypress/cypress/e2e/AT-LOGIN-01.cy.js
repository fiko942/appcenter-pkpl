// AT-LOGIN-01 — Traceability: RQ-MEM-001, FS-MEM-001, TCond-MEM-001/002, CI-MEM-001/002/003
// Scenario: a member signs in with registered credentials and lands on the member dashboard.
describe('AT-LOGIN-01 Login Member', () => {
  beforeEach(() => {
    cy.fixture('member').as('member');
    cy.intercept('GET', '**/member/api/public-stats', { statusCode: 200, body: { data: { formattedMembers: '2.8k+ Member Aktif', uptime: '99.9% Uptime Server' } } });
  });

  it('01 rejects wrong password with an informative error', function () {
    cy.stubMemberSession(false);
    cy.intercept('POST', '**/member/login', { statusCode: 401, body: { status: 'error', message: 'Email atau password salah.' } }).as('login');
    cy.visit('/#/member/login');
    cy.get('#login-email').type(this.member.email);
    cy.get('#login-password').type('WrongPassword!');
    cy.contains('Saya telah membaca dan menyetujui').click();
    cy.get('button[type="submit"]').should('be.enabled').click();
    cy.wait('@login');
    cy.contains('Email atau password salah.').should('be.visible');
    cy.screenshot('AT-LOGIN-01-wrong-password');
  });

  it('02 signs in with valid credentials and opens dashboard', function () {
    let loggedIn = false;
    cy.intercept('GET', '**/member/api/session', (req) => {
      req.reply(loggedIn
        ? { authenticated: true, user: { name: this.member.name, email: this.member.email } }
        : { authenticated: false });
    }).as('session');
    cy.intercept('POST', '**/member/login', (req) => {
      loggedIn = true;
      req.reply({ statusCode: 200, body: { status: 'success', message: 'Login berhasil' } });
    }).as('login');
    cy.intercept('GET', '**/member/api/dashboard', { statusCode: 200, body: { status: 'success', data: { stats: {}, recentOrders: [], licenses: [] } } });
    cy.visit('/#/member/login');
    cy.get('#login-email').type(this.member.email);
    cy.get('#login-password').type(this.member.password);
    cy.contains('Saya telah membaca dan menyetujui').click();
    cy.get('button[type="submit"]').should('be.enabled').click();
    cy.wait('@login');
    cy.location('hash').should('include', '/member/dashboard');
    cy.screenshot('AT-LOGIN-01-valid-login');
  });
});
