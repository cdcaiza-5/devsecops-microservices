import { Test, TestingModule } from '@nestjs/testing';
import { AppController } from './app.controller.js';

describe('AppController', () => {
  let appController: AppController;

  beforeEach(async () => {
    const app: TestingModule = await Test.createTestingModule({
      controllers: [AppController],
    }).compile();

    appController = app.get<AppController>(AppController);
  });

  describe('health', () => {
    it('returns the service health without exposing internal details', () => {
      const response = appController.health();

      expect(response).toMatchObject({
        status: 'ok',
        service: 'servicio-equivocado',
      });
      expect(Number.isNaN(Date.parse(response.timestamp))).toBe(false);
    });
  });
});
