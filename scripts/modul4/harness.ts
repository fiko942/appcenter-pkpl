import prisma from '../../src/config/prisma';
import { MemberController } from '../../src/controllers/memberController';
import { securityRateLimiter } from '../../src/services/securityRateLimiter';
import { downloadService } from '../../src/services/downloadService';
import { sftpService } from '../../src/services/sftpService';
import * as emailService from '../../src/services/emailService';
import * as goqrisService from '../../src/services/goqrisService';

export { prisma, securityRateLimiter, downloadService, sftpService };
export const controller = new MemberController();

export function assert(condition: unknown, message: string): asserts condition {
    if (!condition) throw new Error(message);
}

export function authSession(email = 'member@example.com') {
    return {
        isMemberAuthenticated: true,
        userId: 7,
        userName: 'Member',
        userEmail: email,
        userAvatar: undefined,
    } as any;
}

export function makeRequest(options: { body?: Record<string, unknown>; query?: Record<string, unknown>; session?: any; json?: boolean } = {}) {
    const json = options.json !== false;
    return {
        body: options.body || {},
        query: options.query || {},
        params: {},
        headers: json ? { accept: 'application/json' } : {},
        session: options.session || {},
        ip: '198.51.100.30',
        socket: { remoteAddress: '198.51.100.30' },
        connection: { remoteAddress: '198.51.100.30' },
        is: (type: string) => json && type === 'json',
    } as any;
}

export function makeResponse() {
    const res: any = { statusCode: 200, body: undefined, redirectTo: undefined, sent: undefined };
    res.status = (code: number) => { res.statusCode = code; return res; };
    res.json = (body: unknown) => { res.body = body; return res; };
    res.redirect = (url: string) => { res.redirectTo = url; return res; };
    res.send = (body: unknown) => { res.sent = body; return res; };
    return res;
}

export function unlockRateLimiter() {
    (securityRateLimiter as any).check = () => ({ isLocked: false, remainingSeconds: 0, attemptsLeft: 5 });
    (securityRateLimiter as any).recordFailure = () => ({ isLocked: false, remainingSeconds: 0, attemptsLeft: 4 });
    (securityRateLimiter as any).clear = () => undefined;
}

export function mockSendEmail(impl: (args: any) => Promise<unknown> = async () => ({ ok: true })) {
    (emailService as any).sendEmail = impl;
}

export function mockGoqrisConfig() {
    (goqrisService as any).getGoqrisConfig = async () => ({
        apiKey: 'test-key',
        projectName: 'AppCenter Test',
        callbackUrl: '',
        webhookSecret: '',
        isActive: true,
        expiryMinutes: 1440,
        adminFee: 0,
        adminFeePercent: 0,
    });
}

export async function runCase(id: string, name: string, run: () => Promise<void>) {
    try {
        await run();
        console.log(`PASS ${id}: ${name}`);
    } catch (error) {
        console.error(`FAIL ${id}: ${name}: ${(error as Error).message}`);
        process.exitCode = 1;
    }
}
