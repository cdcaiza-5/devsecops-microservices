import { VersioningType } from '@nestjs/common';
import { ConfigService } from '@nestjs/config';
import { Test, TestingModule } from '@nestjs/testing';
import { JwtModule, JwtService } from '@nestjs/jwt';
import { Reflector } from '@nestjs/core';
import { INestApplication } from '@nestjs/common';
import { AuthController } from '../src/auth/auth.controller.js';
import { AuthService } from '../src/auth/auth.service.js';
import { EmailVerificationService } from '../src/auth/email-verification.service.js';
import { JwtAuthGuard } from '../src/auth/guards/jwt-auth/jwt-auth.guard.js';
import { RolesGuard } from '../src/auth/guards/roles/roles.guard.js';
import { User } from '../src/users/entities/user.entity.js';
import { UsersService } from '../src/users/users.service.js';

describe('AuthController authentication (e2e)', () => {
  const secret = 'integration-test-only-secret-with-sufficient-entropy';
  let app: INestApplication;
  let moduleFixture: TestingModule;
  let jwtService: JwtService;
  let userTokenVersion = 3;
  const usersService = {
    findActiveWithRoles: vi.fn(),
  };

  beforeAll(async () => {
    usersService.findActiveWithRoles.mockImplementation(async (id: string) => {
      if (id !== 'user-1') return null;
      return {
        id,
        username: 'demo-client',
        email: 'demo@example.com',
        tokenVersion: userTokenVersion,
        userRoles: [
          { estado: true, role: { estado: true, rol: 'CLIENTE' } },
          { estado: false, role: { estado: true, rol: 'OPERADOR' } },
        ],
      } as User;
    });

    moduleFixture = await Test.createTestingModule({
      imports: [
        JwtModule.register({
          secret,
          signOptions: {
            algorithm: 'HS256',
            issuer: 'users-service-test',
            audience: 'secure-shop-test',
            expiresIn: 300,
          },
        }),
      ],
      controllers: [AuthController],
      providers: [
        {
          provide: ConfigService,
          useValue: new ConfigService({
            JWT_SECRET: secret,
            JWT_ISSUER: 'users-service-test',
            JWT_AUDIENCE: 'secure-shop-test',
          }),
        },
        { provide: AuthService, useValue: {} },
        { provide: EmailVerificationService, useValue: {} },
        { provide: UsersService, useValue: usersService },
        JwtAuthGuard,
        RolesGuard,
        (await import('../src/auth/strategies/jwt.strategy/jwt.strategy.js')).JwtStrategy,
      ],
    }).compile();

    app = moduleFixture.createNestApplication();
    app.setGlobalPrefix('api');
    app.enableVersioning({ type: VersioningType.URI, defaultVersion: '1' });
    app.useGlobalGuards(
      new JwtAuthGuard(new Reflector()),
      new RolesGuard(new Reflector()),
    );
    jwtService = moduleFixture.get(JwtService);
    await app.listen(0, '127.0.0.1');
  });

  afterAll(async () => {
    await app?.close();
  });

  it('returns 401 when no token is supplied', async () => {
    const response = await fetch(`${await app.getUrl()}/api/v1/auth/me`);
    expect(response.status).toBe(401);
  });

  it('returns the authenticated identity and active roles for a valid token', async () => {
    const token = await jwtService.signAsync({
      sub: 'user-1',
      username: 'demo-client',
      tokenVersion: userTokenVersion,
      typ: 'access',
    });

    const response = await fetch(`${await app.getUrl()}/api/v1/auth/me`, {
      headers: { Authorization: `Bearer ${token}` },
    });

    expect(response.status).toBe(200);
    await expect(response.json()).resolves.toMatchObject({
      userId: 'user-1',
      username: 'demo-client',
      email: 'demo@example.com',
      roles: ['CLIENTE'],
    });
  });

  it('returns 401 when the token version has been revoked', async () => {
    userTokenVersion = 4;
    const revokedToken = await jwtService.signAsync({
      sub: 'user-1',
      username: 'demo-client',
      tokenVersion: 3,
      typ: 'access',
    });

    const response = await fetch(`${await app.getUrl()}/api/v1/auth/me`, {
      headers: { Authorization: `Bearer ${revokedToken}` },
    });

    expect(response.status).toBe(401);
  });
});
